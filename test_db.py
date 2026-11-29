import os, tempfile
os.environ["MARKR_DB"] = os.path.join(tempfile.mkdtemp(), "t.db")
from markr import db

aid = db.create_assignment("  Essay 1 ", "Law", "2026-12-05", "brief.pdf", "The essay must be a PDF.")
a = db.get_assignment(aid)
assert a["title"] == "Essay 1" and a["deadline"] == "2026-12-05"

db.save_requirements(aid, [{"requirement": "PDF", "source_quote": "must be a PDF"},
                           {"requirement": "Cite", "source_quote": "Harvard referencing"}], dropped=1)
reqs = db.get_requirements(aid)
assert [r["requirement"] for r in reqs] == ["PDF", "Cite"] and db.get_assignment(aid)["dropped"] == 1

db.set_manual_done(reqs[1]["id"], True)
assert db.get_requirements(aid)[1]["manual_done"] is True

db.add_check(aid, "draft1.docx", 812, None, [
    {"status": "met", "evidence": "pdf", "note": "", "requirement": "PDF"},
    {"status": "uncertain", "evidence": "", "note": "n"}])
db.add_check(aid, "draft2.docx", 900, None, [{"status": "met", "evidence": "e", "note": ""}] * 2)
assert [c["draft_name"] for c in db.list_checks(aid)] == ["draft2.docx", "draft1.docx"]
assert db.latest_check(aid)["words"] == 900 and db.latest_check(aid)["pages"] is None
assert "requirement" not in db.latest_check(aid)["results"][0]  # only what is needed is stored

# a new checklist invalidates old checks
db.save_requirements(aid, [{"requirement": "New", "source_quote": "new quote text"}], dropped=0)
assert db.list_checks(aid) == []

# deleting an assignment removes everything under it
db.add_check(aid, "d.txt", 5, None, [{"status": "met", "evidence": "e", "note": ""}])
db.delete_assignment(aid)
assert db.get_assignment(aid) is None and db.get_requirements(aid) == [] and db.list_checks(aid) == []

print("database checks passed")
