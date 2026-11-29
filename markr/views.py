"""The three screens of Markr. Each function draws one screen."""
from datetime import date

import requests
import streamlit as st

from markr import db
from markr.check import check_draft
from markr.extract import extract_requirements
from markr.files import FileProblem, read_upload
from markr.llm import LLMNotConfigured, LLMUnavailable, worst_case_seconds
from markr.progress import deadline_info, effective_rows, next_action, sort_key, summarize
from markr.theme import card_html, deadline_pill, esc, requirement_row, section, stats_html, steps_html
from markr.validate import word_count

FILE_TYPES = ["pdf", "docx", "txt"]


# ---- helpers -----------------------------------------------------------------

def go(view, assignment_id=None):
    st.session_state["view"] = view
    st.session_state["assignment_id"] = assignment_id


def flash(kind, message):
    st.session_state["flash"] = (kind, message)


def show_flash():
    item = st.session_state.pop("flash", None)
    if item:
        getattr(st, item[0])(item[1])


def read_input(uploaded, pasted, what):
    """Return (text, pages, name). Shows a friendly error and returns None on a bad file."""
    if uploaded is not None:
        try:
            result = read_upload(uploaded.name, uploaded.getvalue())
        except FileProblem as e:
            st.error(str(e))
            return None
        return result.text, result.pages, uploaded.name
    if pasted.strip():
        return pasted, None, "pasted text"
    st.error(f"Add the {what} first: upload a file or paste the text.")
    return None


def run_ai(label, fn, *args):
    """Call the AI with live progress. Returns the result, or None after showing an error."""
    mins = worst_case_seconds() / 60
    with st.status(f"{label} Usually 10 to 40 seconds, in the worst case about {mins:.1f} minutes.",
                   expanded=True) as status:
        def on_attempt(n, total, last_error):
            note = f" (last try failed: {last_error})" if last_error else ""
            status.update(label=f"{label} Attempt {n} of {total}{note}")

        try:
            out = fn(*args, on_attempt=on_attempt)
            status.update(label="Done", state="complete", expanded=False)
            return out
        except LLMUnavailable as e:
            message = f"The AI service did not answer ({e}). Your work is saved. Try again in a minute."
        except LLMNotConfigured as e:
            message = f"Setup problem: {e}."
        except requests.HTTPError:
            message = "The AI service refused the request. Check the API key in your .env file."
        except ValueError:
            message = "The AI answer could not be read. Please try again."
        status.update(label="Failed", state="error", expanded=False)
    st.error(message)
    return None


def extract_and_save(aid, brief_text):
    out = run_ai("Reading the brief.", extract_requirements, brief_text)
    if out is None:
        return False
    kept, rejected = out
    db.save_requirements(aid, kept, len(rejected))
    if not kept:
        flash("warning", "No verified requirements were found. Try again, or paste clearer text.")
    return bool(kept)


# ---- dashboard ---------------------------------------------------------------

def dashboard():
    assignments = db.list_assignments()
    st.markdown('<div class="mk-tagline">Your assignments, their deadlines, and what is still missing.</div>',
                unsafe_allow_html=True)
    show_flash()
    if not assignments:
        st.markdown(section("00", "Start with your first assignment"), unsafe_allow_html=True)
        st.markdown(steps_html(), unsafe_allow_html=True)
        st.button("Add an assignment", type="primary", on_click=go, args=("new",))
        return

    rows = []
    for a in assignments:
        reqs = db.get_requirements(a["id"])
        summary = summarize(reqs, db.latest_check(a["id"]))
        rows.append((a, summary))
    rows.sort(key=lambda t: sort_key(*t))

    due_soon = sum(1 for a, s in rows
                   if deadline_info(a["deadline"])[1] in ("overdue", "urgent", "soon")
                   and not (s["total"] and s["done"] == s["total"]))
    needs_work = sum(1 for _, s in rows if s["counts"]["missing"])
    st.markdown(stats_html_dashboard(len(rows), due_soon, needs_work), unsafe_allow_html=True)

    for a, summary in rows:
        label, level = deadline_info(a["deadline"])
        with st.container(border=True):
            st.markdown(card_html(a, summary, label, level, next_action(summary)), unsafe_allow_html=True)
            st.button("Open", key=f"open_{a['id']}", on_click=go, args=("detail", a["id"]))
    st.button("Add another assignment", on_click=go, args=("new",))


def stats_html_dashboard(total, due_soon, needs_work):
    cells = [(total, "Assignments", ""), (due_soon, "Due within 7 days", "uncertain" if due_soon else ""),
             (needs_work, "With missing items", "missing" if needs_work else "")]
    out = ""
    for n, label, cls in cells:
        color = f" mk-{cls}" if cls else ""
        out += f'<div><div class="mk-stat-n{color}">{n}</div><div class="mk-stat-l">{label}</div></div>'
    return f'<div class="mk-stats">{out}</div>'


# ---- new assignment ----------------------------------------------------------

def new_assignment():
    st.markdown(section("01", "Add an assignment"), unsafe_allow_html=True)
    st.markdown(steps_html(), unsafe_allow_html=True)
    show_flash()
    title = st.text_input("Title", placeholder="e.g. Essay 1, Lab report 3")
    left, right = st.columns(2)
    course = left.text_input("Course (optional)")
    has_deadline = right.checkbox("I know the deadline")
    deadline = right.date_input("Deadline", value=date.today(), disabled=not has_deadline)
    brief_file = st.file_uploader("Brief (PDF, Word or TXT)", type=FILE_TYPES, key="brief_file")
    brief_paste = st.text_area("Or paste the brief text", height=150)

    if st.button("Save and extract requirements", type="primary"):
        if not title.strip():
            st.error("Give the assignment a title.")
            return
        got = read_input(brief_file, brief_paste, "brief")
        if got is None:
            return
        text, _, name = got
        aid = db.create_assignment(title, course, deadline.isoformat() if has_deadline else None, name, text)
        if extract_and_save(aid, text):
            flash("success", "Checklist ready. Next, upload your draft in the second tab.")
        else:
            flash("info", "The assignment is saved. The checklist is not ready yet, press "
                          "'Extract requirements' to try again.")
        go("detail", aid)
        st.rerun()
    st.button("Cancel", on_click=go, args=("dashboard",))


# ---- assignment detail -------------------------------------------------------

def assignment_detail():
    aid = st.session_state.get("assignment_id")
    a = db.get_assignment(aid) if aid else None
    if not a:
        go("dashboard")
        st.rerun()
        return
    reqs = db.get_requirements(aid)
    checks = db.list_checks(aid)
    latest = checks[0] if checks else None
    summary = summarize(reqs, latest)
    label, level = deadline_info(a["deadline"])

    st.markdown(f'<div class="mk-card-title">{esc(a["title"])}</div>'
                f'<div class="mk-card-course">{esc(a["course"])}</div>'
                f'{deadline_pill(label, level)}'
                f'<div class="mk-next"><b>Next</b>{esc(next_action(summary))}</div>',
                unsafe_allow_html=True)
    show_flash()

    tab_list, tab_check, tab_history = st.tabs(["Checklist", "Check a draft", "History"])
    with tab_list:
        checklist_tab(a, reqs, latest, summary)
    with tab_check:
        check_tab(a, reqs, latest)
    with tab_history:
        history_tab(checks)
    manage(a, bool(reqs))


def checklist_tab(a, reqs, latest, summary):
    if not reqs:
        st.info("There is no checklist yet. The brief is saved, so nothing is lost.")
        if st.button("Extract requirements", type="primary", key="extract_btn"):
            if extract_and_save(a["id"], a["brief_text"]):
                st.rerun()
        with st.expander("Saved brief text"):
            st.text(a["brief_text"][:6000])
        return
    if a["dropped"]:
        st.markdown(f'<div class="mk-small">{a["dropped"]} proposed requirement(s) were removed because '
                    "their quote was not found in the brief.</div>", unsafe_allow_html=True)
    st.markdown(f'<div class="mk-small">{summary["done"]} of {summary["total"]} done. Tick "I checked this '
                "myself\" for things Markr cannot see, like the file format or how to submit.</div>",
                unsafe_allow_html=True)
    for row in effective_rows(reqs, latest):
        st.markdown(f'<div class="mk-list">{requirement_row(row, status=row["state"], evidence=row["evidence"], note=row["note"])}</div>',
                    unsafe_allow_html=True)
        ticked = st.checkbox("I checked this myself", value=row["manual_done"], key=f"manual_{row['id']}")
        if ticked != row["manual_done"]:
            db.set_manual_done(row["id"], ticked)
            st.rerun()


def check_tab(a, reqs, latest):
    ready = bool(reqs)
    if not ready:
        st.info("Step 3 unlocks once the checklist exists. Go to the Checklist tab to extract it.")
    draft_file = st.file_uploader("Draft (PDF, Word or TXT)", type=FILE_TYPES,
                                  key=f"draft_file_{a['id']}", disabled=not ready)
    draft_paste = st.text_area("Or paste your draft", height=150, key=f"draft_paste_{a['id']}", disabled=not ready)
    if st.button("Check my draft", type="primary", disabled=not ready, key=f"check_btn_{a['id']}"):
        got = read_input(draft_file, draft_paste, "draft")
        if got is not None:
            text, pages, name = got
            results = run_ai("Checking your draft.", check_draft, reqs, text, pages)
            if results is not None:
                db.add_check(a["id"], name, word_count(text), pages, results)
                flash("success", "Check saved. Results are below and in History.")
                st.rerun()
    if latest:
        show_result(reqs, latest)


def show_result(reqs, check):
    when = check["created_at"][:16].replace("T", " ")
    st.markdown(f'<div class="mk-sub">Latest result: {esc(check["draft_name"])}, {when} UTC</div>',
                unsafe_allow_html=True)
    s = summarize(reqs, check)
    counts = {k: s["counts"][k] for k in ("met", "missing", "uncertain")}
    counts["met"] += s["counts"]["manual"]
    st.markdown(stats_html(check["words"], check["pages"], counts), unsafe_allow_html=True)
    if check["pages"] is None:
        st.markdown('<div class="mk-small">Page count is only measured for PDFs. For Word files, check '
                    "the page limit in Word.</div>", unsafe_allow_html=True)
    rows = "".join(requirement_row(r, status=r["state"], evidence=r["evidence"], note=r["note"])
                   for r in effective_rows(reqs, check))
    st.markdown(f'<div class="mk-list">{rows}</div>', unsafe_allow_html=True)


def history_tab(checks):
    if not checks:
        st.markdown('<div class="mk-small">No checks yet. Each draft you check is saved here, so you '
                    "can see your progress.</div>", unsafe_allow_html=True)
        return
    table = [{"When (UTC)": c["created_at"][:16].replace("T", " "), "File": c["draft_name"],
              "Words": c["words"], "Pages": c["pages"] if c["pages"] is not None else "n/a",
              "Met": sum(r["status"] == "met" for r in c["results"]),
              "Missing": sum(r["status"] == "missing" for r in c["results"]),
              "Uncertain": sum(r["status"] == "uncertain" for r in c["results"])} for c in checks]
    st.dataframe(table, hide_index=True)


def manage(a, has_reqs):
    with st.expander("Edit or delete this assignment"):
        with st.form(f"edit_{a['id']}"):
            title = st.text_input("Title", value=a["title"])
            course = st.text_input("Course", value=a["course"])
            has_deadline = st.checkbox("Deadline set", value=bool(a["deadline"]))
            deadline = st.date_input("Deadline", value=date.fromisoformat(a["deadline"]) if a["deadline"] else date.today())
            if st.form_submit_button("Save changes") and title.strip():
                db.update_assignment(a["id"], title, course, deadline.isoformat() if has_deadline else None)
                st.rerun()
        if has_reqs:
            st.markdown('<div class="mk-small">Extracting again replaces the checklist and removes '
                        "the saved checks, because they belong to the old checklist.</div>", unsafe_allow_html=True)
            if st.checkbox("I understand", key=f"confirm_re_{a['id']}") and st.button("Extract again", key=f"re_{a['id']}"):
                if extract_and_save(a["id"], a["brief_text"]):
                    st.rerun()
        if st.checkbox("Yes, delete this assignment and everything saved for it", key=f"confirm_del_{a['id']}"):
            if st.button("Delete assignment", key=f"del_{a['id']}"):
                db.delete_assignment(a["id"])
                flash("info", "Assignment deleted.")
                go("dashboard")
                st.rerun()
    st.button("Back to dashboard", on_click=go, args=("dashboard",))
