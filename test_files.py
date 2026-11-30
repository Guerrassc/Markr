import io, zipfile
from markr.files import read_upload, FileProblem

def make_docx(paragraphs, table_cells=()):
    ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    body = "".join(f"<w:p><w:r><w:t>{p}</w:t></w:r></w:p>" for p in paragraphs)
    for cell in table_cells:
        body += f"<w:tbl><w:tr><w:tc><w:p><w:r><w:t>{cell}</w:t></w:r></w:p></w:tc></w:tr></w:tbl>"
    xml = f'<?xml version="1.0"?><w:document {ns}><w:body>{body}</w:body></w:document>'
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("word/document.xml", xml)
    return buf.getvalue()

def problem(name, data):
    try:
        read_upload(name, data)
    except FileProblem as e:
        return str(e)
    raise AssertionError(f"{name} should have been rejected")

# docx: paragraphs and table cells are read, page count is unknown
r = read_upload("essay.docx", make_docx(["Hello world.", "Second paragraph."], ["Table cell"]))
assert "Hello world." in r.text and "Second paragraph." in r.text and "Table cell" in r.text
assert r.pages is None

# txt: utf-8 and Windows-1252 both work
assert read_upload("a.txt", "Café".encode("utf-8")).text == "Café"
assert read_upload("a.txt", "Café".encode("cp1252")).text == "Café"

# every bad file gives a student-friendly message, never a raw error
assert "damaged" in problem("broken.pdf", b"%PDF-1.4 this is not really a pdf")
assert "valid Word" in problem("fake.docx", b"just some text")
assert "valid Word" in problem("zip.docx", b"PK\x03\x04garbage")
assert "empty" in problem("empty.txt", b"")
assert "old Word format" in problem("old.doc", b"\xd0\xcf\x11\xe0")
assert "No text found" in problem("blank.docx", make_docx([""]))
assert "PDF, Word" in problem("pic.png", b"x")

# --- a missing 'cryptography' package for an encrypted PDF is reported as what it is, not as "damaged"
from unittest import mock
from pypdf.errors import DependencyError
with mock.patch("markr.files.PdfReader", side_effect=DependencyError("cryptography>=3.1 is required")):
    msg = problem("locked.pdf", b"%PDF-1.7 x")
assert "cryptography" in msg and "damaged" not in msg

print("file reader checks passed")
