# Architecture (M3 running product, updated after the M3 feedback)

```mermaid
flowchart LR
  U[["Student in browser"]] -->|"clicks, files, pasted text"| APP["app.py<br/>router and theme"]
  APP --> VW["markr/views.py<br/>dashboard, new assignment,<br/>assignment page with tabs"]
  VW -->|"file name and bytes"| FI["markr/files.py<br/>PDF (pypdf), DOCX (zip + XML), TXT<br/>friendly errors"]
  FI -->|"text, page count"| VW
  VW <-->|"assignments, checklist, checks"| DB[("data/markr.db<br/>SQLite, local only")]
  DB --> PR["markr/progress.py<br/>progress, deadlines, next action"]
  PR --> VW
  VW -->|"brief text"| EX["markr/extract.py<br/>prompt: extract_requirements_v2"]
  VW -->|"checklist + draft text"| CK["markr/check.py<br/>prompt: check_draft_v1"]
  EX --> LLM["markr/llm.py<br/>HTTP, 3 tries, 45 s timeout,<br/>progress callback"]
  CK --> LLM
  LLM -->|"JSON request"| G[["Google Gemini API<br/>gemini-3.5-flash-lite"]]
  G -->|"JSON answer"| LLM
  LLM --> V["markr/validate.py<br/>quote must appear in the text"]
  V -->|"checked checklist or verdicts"| VW
  ENV[".env: GEMINI_API_KEY, MARKR_MODEL_SMALL"] -.-> LLM
  APP -.->|"CSS import"| GF[["Google Fonts<br/>fonts.googleapis.com"]]
  subgraph OUT["Trust boundary: leaves your computer"]
    G
    GF
  end
```

- **What goes where:** the brief text and, for a check, the draft text go to Google Gemini. The browser also contacts Google Fonts to load the fonts (no text from the student is sent there). Nothing else leaves the machine. The API key stays in the local `.env`, which is not committed.
- **Data store:** SQLite file `data/markr.db` (git-ignored). Tables: `assignments` (title, course, deadline, brief text), `requirements` (checklist, plus the student's own "checked" ticks), `checks` (file name, counts, verdicts with evidence quotes). The draft text itself is not stored.
- **Model:** `gemini-3.5-flash-lite` through the Gemini `generateContent` endpoint, temperature 0, JSON output. The name is read from `.env`.
- **Code checks around the AI:** a requirement is dropped when its `source_quote` is not found in the brief; a "met" becomes "uncertain" when its evidence is not found in the draft; word and page counts are computed by code; progress, deadline labels and the next action are computed by code from the saved data.
- **Failure handling:** retries on 429/5xx/timeouts with the attempt number on screen, worst case about 2.4 minutes, then a message. The assignment is saved before the AI is called, so a failed call loses nothing and can be retried from the Checklist tab. Corrupt, encrypted, scanned and old `.doc` files give a clear message instead of an error.
