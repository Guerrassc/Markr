"""Local SQLite storage: assignments, their checklist, and every draft check.

The database lives in data/markr.db (git-ignored, set MARKR_DB to move it).
It stores the brief text and the checklist. For a draft check it stores only the
file name, the counts and the evidence quotes, never the whole draft.
"""
import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS assignments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    course TEXT NOT NULL DEFAULT '',
    deadline TEXT,
    brief_name TEXT NOT NULL DEFAULT '',
    brief_text TEXT NOT NULL,
    dropped INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS requirements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    assignment_id INTEGER NOT NULL REFERENCES assignments(id) ON DELETE CASCADE,
    position INTEGER NOT NULL,
    requirement TEXT NOT NULL,
    source_quote TEXT NOT NULL,
    manual_done INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS checks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    assignment_id INTEGER NOT NULL REFERENCES assignments(id) ON DELETE CASCADE,
    created_at TEXT NOT NULL,
    draft_name TEXT NOT NULL DEFAULT '',
    words INTEGER NOT NULL,
    pages INTEGER,
    results TEXT NOT NULL
);
"""


def db_path():
    default = Path(__file__).parent.parent / "data" / "markr.db"
    return Path(os.environ.get("MARKR_DB", default))


@contextmanager
def connect():
    path = db_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# ---- assignments -------------------------------------------------------------

def create_assignment(title, course, deadline, brief_name, brief_text):
    with connect() as c:
        cur = c.execute(
            "INSERT INTO assignments (title, course, deadline, brief_name, brief_text, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (title.strip(), course.strip(), deadline, brief_name, brief_text, now()))
        return cur.lastrowid


def get_assignment(aid):
    with connect() as c:
        row = c.execute("SELECT * FROM assignments WHERE id = ?", (aid,)).fetchone()
        return dict(row) if row else None


def list_assignments():
    with connect() as c:
        return [dict(r) for r in c.execute("SELECT * FROM assignments ORDER BY id")]


def update_assignment(aid, title, course, deadline):
    with connect() as c:
        c.execute("UPDATE assignments SET title = ?, course = ?, deadline = ? WHERE id = ?",
                  (title.strip(), course.strip(), deadline, aid))


def delete_assignment(aid):
    with connect() as c:
        c.execute("DELETE FROM assignments WHERE id = ?", (aid,))


# ---- requirements ------------------------------------------------------------

def save_requirements(aid, requirements, dropped):
    """Replace the checklist. Old checks refer to the old list, so they are removed too."""
    with connect() as c:
        c.execute("DELETE FROM requirements WHERE assignment_id = ?", (aid,))
        c.execute("DELETE FROM checks WHERE assignment_id = ?", (aid,))
        c.executemany(
            "INSERT INTO requirements (assignment_id, position, requirement, source_quote) VALUES (?, ?, ?, ?)",
            [(aid, i, r["requirement"], r["source_quote"]) for i, r in enumerate(requirements)])
        c.execute("UPDATE assignments SET dropped = ? WHERE id = ?", (dropped, aid))


def get_requirements(aid):
    with connect() as c:
        rows = c.execute("SELECT * FROM requirements WHERE assignment_id = ? ORDER BY position", (aid,))
        return [{**dict(r), "manual_done": bool(r["manual_done"])} for r in rows]


def set_manual_done(req_id, done):
    with connect() as c:
        c.execute("UPDATE requirements SET manual_done = ? WHERE id = ?", (1 if done else 0, req_id))


# ---- checks ------------------------------------------------------------------

def add_check(aid, draft_name, words, pages, results):
    slim = [{"status": r["status"], "evidence": r.get("evidence", ""), "note": r.get("note", "")}
            for r in results]
    with connect() as c:
        cur = c.execute(
            "INSERT INTO checks (assignment_id, created_at, draft_name, words, pages, results) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (aid, now(), draft_name, words, pages, json.dumps(slim)))
        return cur.lastrowid


def _check(row):
    return {**dict(row), "results": json.loads(row["results"])}


def list_checks(aid):
    """Newest first."""
    with connect() as c:
        rows = c.execute("SELECT * FROM checks WHERE assignment_id = ? ORDER BY id DESC", (aid,))
        return [_check(r) for r in rows]


def latest_check(aid):
    checks = list_checks(aid)
    return checks[0] if checks else None
