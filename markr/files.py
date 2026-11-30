"""Read uploaded files (PDF, DOCX, TXT) into plain text.

Every problem a student can cause (corrupt file, scanned PDF, old .doc format,
password-protected file) becomes a FileProblem with a message written for the
student, so the app never shows a raw Python error.
"""
import io
import zipfile
import xml.etree.ElementTree as ET
from collections import namedtuple

from pypdf import PdfReader
from pypdf.errors import DependencyError

ReadResult = namedtuple("ReadResult", ["text", "pages"])

MAX_BYTES = 15 * 1024 * 1024
MAX_UNZIPPED = 60 * 1024 * 1024  # guard against zip bombs inside a .docx
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

PASTE_HINT = "You can also paste the text instead."


class FileProblem(Exception):
    """A problem with an uploaded file, with a message safe to show the student."""


def read_upload(name, data):
    """Return ReadResult(text, pages). `pages` is None when it cannot be measured."""
    lower = name.lower()
    if len(data) == 0:
        raise FileProblem(f"{name} is empty.")
    if len(data) > MAX_BYTES:
        raise FileProblem(f"{name} is larger than {MAX_BYTES // (1024 * 1024)} MB. {PASTE_HINT}")
    if lower.endswith(".pdf"):
        result = _read_pdf(name, data)
    elif lower.endswith(".docx"):
        result = _read_docx(name, data)
    elif lower.endswith(".doc"):
        raise FileProblem(
            f"{name} is an old Word format (.doc). Open it in Word and use "
            "File > Save as > Word Document (.docx), then upload that.")
    elif lower.endswith(".txt"):
        result = _read_txt(data)
    else:
        raise FileProblem(f"{name}: Markr reads PDF, Word (.docx) and TXT files.")
    if not result.text.strip():
        raise FileProblem(
            f"No text found in {name}. If it is a scan or a photo, Markr cannot read it. {PASTE_HINT}")
    return result


def _read_txt(data):
    for encoding in ("utf-8-sig", "cp1252"):
        try:
            return ReadResult(data.decode(encoding), None)
        except UnicodeDecodeError:
            continue
    return ReadResult(data.decode("latin-1"), None)


def _read_pdf(name, data):
    # pypdf raises many different exception types on damaged files, so this
    # boundary catches broadly and turns them into one clear message.
    try:
        reader = PdfReader(io.BytesIO(data))
        if reader.is_encrypted and not reader.decrypt(""):
            raise FileProblem(f"{name} is password-protected. Remove the password and upload it again.")
        text = "\n".join((page.extract_text() or "") for page in reader.pages)
        return ReadResult(text, len(reader.pages))
    except FileProblem:
        raise
    except DependencyError:
        raise FileProblem(
            f"{name} is encrypted and Markr is missing a component to open it. "
            "Run: pip install -r requirements.txt (it needs the 'cryptography' package).")
    except Exception:
        raise FileProblem(
            f"{name} could not be opened. It may be damaged. Try exporting it as a PDF "
            f"again, or upload a .docx. {PASTE_HINT}")


def _read_docx(name, data):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            info = z.getinfo("word/document.xml")
            if info.file_size > MAX_UNZIPPED:
                raise FileProblem(f"{name} is too large to read. {PASTE_HINT}")
            xml = z.read("word/document.xml")
        root = ET.fromstring(xml)
    except FileProblem:
        raise
    except (zipfile.BadZipFile, KeyError, ET.ParseError):
        raise FileProblem(
            f"{name} does not look like a valid Word (.docx) file. It may be damaged, "
            f"or renamed from another format. {PASTE_HINT}")
    paragraphs = []
    for p in root.iter(W + "p"):  # includes paragraphs inside tables
        parts = []
        for el in p.iter():
            if el.tag == W + "t" and el.text:
                parts.append(el.text)
            elif el.tag == W + "tab":
                parts.append("\t")
            elif el.tag in (W + "br", W + "cr"):
                parts.append("\n")
        paragraphs.append("".join(parts))
    # The page count of a .docx depends on how Word lays it out, so code cannot measure it.
    return ReadResult("\n".join(paragraphs), None)
