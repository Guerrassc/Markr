import html

STATUS_TEXT = {"met": "Met", "missing": "Missing", "uncertain": "Uncertain",
               "manual": "Checked by you", "unchecked": "Not checked yet"}

LIGHT = {
    "ink": "#1c1c1c", "muted": "#6b665d", "line": "#e3ddd2", "paper": "#faf8f4",
    "panel": "#f3eee4", "field": "#ffffff", "accent": "#1f2a44", "accent_text": "#ffffff",
    "gold": "#b08d4a", "met": "#2f6b4f", "missing": "#9b3b35", "uncertain": "#8a6d1f",
}
DARK = {
    "ink": "#ece8df", "muted": "#a39e93", "line": "#34312c", "paper": "#141413",
    "panel": "#1d1c1a", "field": "#1d1c1a", "accent": "#ece8df", "accent_text": "#141413",
    "gold": "#c8a96e", "met": "#6fbf9a", "missing": "#e0847d", "uncertain": "#d4b05a",
}

FONTS = "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap');"

STATIC = """
html, body, [data-testid="stAppViewContainer"] { background: var(--paper) !important; }
.stApp { background: var(--paper) !important; color: var(--ink) !important; font-family: 'Inter', -apple-system, 'Segoe UI', Roboto, sans-serif; }
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stStatusWidget"] { color: var(--muted); }
.block-container { max-width: 760px; padding-top: 3.5rem; padding-bottom: 5rem; }
.stApp textarea, .stApp button, .stApp input { font-family: 'Inter', -apple-system, 'Segoe UI', Roboto, sans-serif !important; }

[data-testid="stWidgetLabel"] p { color: var(--ink); font-weight: 500; }
[data-testid="stTextArea"] [data-baseweb="textarea"], [data-testid="stTextArea"] [data-baseweb="base-input"] { background: var(--field); border-radius: 2px; }
[data-testid="stTextArea"] [data-baseweb="textarea"] { border: 1px solid var(--line); }
[data-testid="stTextArea"] textarea { background: var(--field); color: var(--ink); -webkit-text-fill-color: var(--ink); }
[data-testid="stFileUploaderDropzone"] { background: var(--field); border: 1px dashed var(--line); border-radius: 2px; }
[data-testid="stFileUploaderDropzone"] span, [data-testid="stFileUploaderDropzone"] small { color: var(--muted); }
[data-testid="stFileUploaderFileName"] { color: var(--ink); }
[data-testid="stSpinner"], [data-testid="stSpinner"] p, [data-testid="stSpinner"] div { color: var(--muted); }
[data-testid="stAlert"] { background: var(--panel); border: 1px solid var(--missing); border-radius: 2px; }
[data-testid="stAlert"] p { color: var(--ink); }

.stButton > button { border-radius: 2px; font-weight: 500; padding: 0.55rem 1.5rem; }
[data-testid="stBaseButton-primary"] { background: var(--accent) !important; border: 1px solid var(--accent) !important; }
[data-testid="stBaseButton-primary"] p { color: var(--accent-text) !important; }
[data-testid="stBaseButton-primary"]:hover { opacity: 0.88; }
[data-testid="stBaseButton-secondary"] { background: transparent !important; border: 1px solid var(--line) !important; }
[data-testid="stBaseButton-secondary"] p { color: var(--ink) !important; }
[data-testid="stBaseButton-secondary"]:hover { border-color: var(--gold) !important; }

.st-key-theme_toggle { position: fixed; top: 0.8rem; right: 1.2rem; z-index: 1000; width: auto !important; }
.st-key-theme_toggle .stButton > button { padding: 0.3rem 0.9rem; font-size: 0.82rem; }

.mk-brand { font-family: 'Source Serif 4', Georgia, serif; font-size: 3.2rem; font-weight: 600; letter-spacing: -0.03em; line-height: 1.05; color: var(--ink); }
.mk-brand::after { content: ""; display: block; width: 48px; height: 3px; background: var(--gold); margin-top: 0.9rem; }
.mk-tagline { color: var(--muted); font-size: 1.05rem; margin: 1.1rem 0 1.6rem; line-height: 1.5; }
.mk-note { border-left: 3px solid var(--gold); background: var(--panel); padding: 0.85rem 1.1rem; color: var(--muted); font-size: 0.88rem; line-height: 1.55; margin-bottom: 1.6rem; }

.mk-eyebrow { text-transform: uppercase; letter-spacing: 0.14em; font-size: 0.72rem; font-weight: 600; color: var(--muted); margin-top: 2.5rem; }
.mk-h2 { font-family: 'Source Serif 4', Georgia, serif; font-size: 1.7rem; font-weight: 600; letter-spacing: -0.01em; margin: 0.2rem 0 1rem; color: var(--ink); }
.mk-sub { font-family: 'Source Serif 4', Georgia, serif; font-size: 1.2rem; font-weight: 600; margin: 2rem 0 0.6rem; color: var(--ink); }
.mk-small { color: var(--muted); font-size: 0.85rem; margin: 0.4rem 0 0.8rem; }

.mk-list { margin: 0.5rem 0 1rem; }
.mk-row { border-top: 1px solid var(--line); padding: 1.1rem 0 1.2rem; }
.mk-row:last-child { border-bottom: 1px solid var(--line); }
.mk-status { display: inline-block; font-size: 0.68rem; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; padding: 0.18rem 0.55rem; border: 1px solid currentColor; border-radius: 2px; margin-bottom: 0.5rem; }
.mk-req { font-weight: 500; font-size: 1rem; line-height: 1.45; margin: 0 0 0.55rem; color: var(--ink); }
.mk-quote { border-left: 2px solid var(--line); padding-left: 0.85rem; color: var(--muted); font-size: 0.87rem; line-height: 1.55; margin: 0.4rem 0; }
.mk-quote b { display: block; font-weight: 600; font-size: 0.66rem; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 0.1rem; }
.mk-hint { color: var(--muted); font-size: 0.82rem; font-style: italic; margin-top: 0.4rem; }

.mk-stats { display: flex; flex-wrap: wrap; gap: 2.2rem; padding: 1.3rem 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); margin: 0.5rem 0 1.4rem; }
.mk-stat-n { font-family: 'Source Serif 4', Georgia, serif; font-size: 2.1rem; font-weight: 600; line-height: 1; color: var(--ink); }
.mk-stat-l { font-size: 0.68rem; text-transform: uppercase; letter-spacing: 0.12em; color: var(--muted); margin-top: 0.35rem; }

[data-baseweb="tab"] p { color: var(--muted); font-weight: 500; }
[data-baseweb="tab"][aria-selected="true"] p { color: var(--ink); }
[data-baseweb="tab-highlight"] { background: var(--gold) !important; }
[data-baseweb="tab-border"] { background: var(--line) !important; }
[data-testid="stVerticalBlockBorderWrapper"] { border-color: var(--line) !important; border-radius: 2px; background: var(--field); }
[data-testid="stCheckbox"] p, [data-testid="stDateInput"] label p, [data-testid="stTextInput"] label p { color: var(--ink); }
[data-testid="stTextInput"] input, [data-testid="stDateInput"] input { background: var(--field); color: var(--ink); }
[data-testid="stExpander"] { border-color: var(--line); background: var(--field); }
[data-testid="stExpander"] summary p { color: var(--ink); }

.mk-brand-sm { font-family: 'Source Serif 4', Georgia, serif; font-size: 1.5rem; font-weight: 600; letter-spacing: -0.02em; color: var(--ink); }
.mk-steps { display: flex; gap: 0.6rem; margin: 0.6rem 0 1.6rem; flex-wrap: wrap; }
.mk-step { flex: 1 1 180px; border: 1px solid var(--line); background: var(--panel); padding: 0.7rem 0.9rem; border-radius: 2px; }
.mk-step b { display: block; font-size: 0.66rem; text-transform: uppercase; letter-spacing: 0.12em; color: var(--gold); margin-bottom: 0.15rem; }
.mk-step span { font-size: 0.86rem; color: var(--ink); line-height: 1.4; }
.mk-card-title { font-family: 'Source Serif 4', Georgia, serif; font-size: 1.25rem; font-weight: 600; margin: 0; color: var(--ink); }
.mk-card-course { color: var(--muted); font-size: 0.82rem; margin: 0.1rem 0 0.5rem; }
.mk-pill { display: inline-block; font-size: 0.7rem; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; padding: 0.15rem 0.55rem; border: 1px solid currentColor; border-radius: 2px; }
.mk-pill.none, .mk-pill.ok { color: var(--muted); }
.mk-pill.soon { color: var(--uncertain); }
.mk-pill.urgent, .mk-pill.overdue { color: var(--missing); }
.mk-bar { height: 6px; background: var(--line); border-radius: 1px; margin: 0.7rem 0 0.4rem; overflow: hidden; }
.mk-bar > div { height: 100%; background: var(--met); }
.mk-counts { color: var(--muted); font-size: 0.8rem; }
.mk-next { margin-top: 0.55rem; font-size: 0.92rem; color: var(--ink); }
.mk-next b { color: var(--gold); font-size: 0.66rem; text-transform: uppercase; letter-spacing: 0.12em; margin-right: 0.5rem; }
.mk-manual { color: var(--met); }
.mk-unchecked { color: var(--muted); }

.mk-met { color: var(--met); }
.mk-missing { color: var(--missing); }
.mk-uncertain { color: var(--uncertain); }
"""


def build_css(dark=False):
    colors = DARK if dark else LIGHT
    variables = "".join(f"--{k.replace('_', '-')}: {v};" for k, v in colors.items())
    scheme = "dark" if dark else "light"
    root = ":root {" + variables + f"color-scheme: {scheme};" + "}"
    return "<style>" + FONTS + root + STATIC + "</style>"


def esc(text):
    clean = " ".join(str(text or "").split())
    return html.escape(clean).replace("$", "&#36;")


def section(number, title):
    return f'<div class="mk-eyebrow">Step {number}</div><div class="mk-h2">{esc(title)}</div>'


def requirement_row(req, status=None, evidence="", note=""):
    parts = ['<div class="mk-row">']
    if status in STATUS_TEXT:
        parts.append(f'<span class="mk-status mk-{status}">{STATUS_TEXT[status]}</span>')
    parts.append(f'<div class="mk-req">{esc(req["requirement"])}</div>')
    parts.append(f'<div class="mk-quote"><b>In the brief</b>{esc(req["source_quote"])}</div>')
    if evidence:
        parts.append(f'<div class="mk-quote"><b>In your draft</b>{esc(evidence)}</div>')
    if note:
        parts.append(f'<div class="mk-hint">{esc(note)}</div>')
    parts.append("</div>")
    return "".join(parts)


def stats_html(words, pages, counts):
    items = [(words, "Words", "")]
    if pages:
        items.append((pages, "Pages", ""))
    items += [(counts["met"], "Met", "met"),
              (counts["missing"], "Missing", "missing"),
              (counts["uncertain"], "Uncertain", "uncertain")]
    cells = ""
    for n, label, cls in items:
        color = f" mk-{cls}" if cls else ""
        cells += f'<div><div class="mk-stat-n{color}">{n}</div><div class="mk-stat-l">{label}</div></div>'
    return f'<div class="mk-stats">{cells}</div>'


def steps_html(active=None):
    items = [("Step 1", "Add the brief", "PDF, Word or pasted text"),
             ("Step 2", "Review the checklist", "Every rule quotes the brief"),
             ("Step 3", "Check your draft", "PDF, Word or pasted text, as often as you like")]
    cells = "".join(f'<div class="mk-step"><b>{a}</b><span><strong>{esc(t)}</strong><br>{esc(d)}</span></div>'
                    for a, t, d in items)
    return f'<div class="mk-steps">{cells}</div>'


def deadline_pill(label, level):
    return f'<span class="mk-pill {level}">{esc(label)}</span>'


def card_html(a, summary, deadline_label, level, action):
    c = summary["counts"]
    if summary["total"]:
        counts = (f'{summary["done"]} of {summary["total"]} done &middot; {c["missing"]} missing '
                  f'&middot; {c["uncertain"]} uncertain &middot; {c["unchecked"]} not checked')
    else:
        counts = "No checklist yet"
    course = f'<div class="mk-card-course">{esc(a["course"])}</div>' if a["course"] else '<div class="mk-card-course"></div>'
    return (f'<div class="mk-card-title">{esc(a["title"])}</div>{course}'
            f'{deadline_pill(deadline_label, level)}'
            f'<div class="mk-bar"><div style="width:{summary["percent"]}%"></div></div>'
            f'<div class="mk-counts">{counts}</div>'
            f'<div class="mk-next"><b>Next</b>{esc(action)}</div>')
