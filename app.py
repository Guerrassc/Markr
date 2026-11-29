import streamlit as st

from markr import views
from markr.theme import build_css

st.set_page_config(page_title="Markr", layout="centered")

st.session_state.setdefault("dark", False)
st.session_state.setdefault("view", "dashboard")


def flip_theme():
    st.session_state["dark"] = not st.session_state["dark"]


with st.container(key="theme_toggle"):
    st.button("Light mode" if st.session_state["dark"] else "Dark mode", key="theme_btn", on_click=flip_theme)

st.markdown(build_css(st.session_state["dark"]), unsafe_allow_html=True)

view = st.session_state["view"]
if view == "dashboard":
    st.markdown('<div class="mk-brand">Markr</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="mk-brand-sm">Markr</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="mk-note">Your brief and draft are sent to Google Gemini for analysis. '
    "Only upload text you are allowed to share. Markr checks your work, it never writes it. "
    "Your assignments are saved on this computer only.</div>",
    unsafe_allow_html=True,
)

if view == "new":
    views.new_assignment()
elif view == "detail":
    views.assignment_detail()
else:
    views.dashboard()
