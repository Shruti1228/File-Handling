import streamlit as st
from pathlib import Path
from datetime import datetime

# ----------------------------- Config ----------------------------- #

st.set_page_config(
    page_title="FileVault",
    page_icon="🗝️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

STORAGE_DIR = Path(__file__).parent / "storage"
STORAGE_DIR.mkdir(exist_ok=True)

if "active_tab" not in st.session_state:
    st.session_state.active_tab = "create"

# ----------------------------- Helpers ----------------------------- #

def list_files():
    return sorted([p for p in STORAGE_DIR.iterdir() if p.is_file()], key=lambda p: p.name.lower())


def human_size(num_bytes: int) -> str:
    n = float(num_bytes)
    for unit in ["B", "KB", "MB", "GB"]:
        if n < 1024:
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


def safe_path(name: str) -> Path:
    candidate = (STORAGE_DIR / name).resolve()
    if STORAGE_DIR.resolve() not in candidate.parents and candidate != STORAGE_DIR.resolve():
        raise ValueError("Invalid file name.")
    return candidate


def set_tab(tab):
    st.session_state.active_tab = tab


# ----------------------------- Styling ----------------------------- #

st.markdown(
    """
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
    <style>
        html, body, [data-testid="stAppViewContainer"] {
            background-color: #17131C;
            color: #EDE3E8;
            font-family: 'Inter', sans-serif;
        }
        [data-testid="stHeader"] { background-color: transparent; }
        .block-container { max-width: 720px; padding-top: 3.2rem; margin: 0 auto; }

        /* ---------- Header ---------- */
        .app-title {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 2.6rem;
            font-weight: 700;
            letter-spacing: 0.01em;
            color: #F2E9EE;
            text-align: center;
            margin-bottom: 0.1rem;
        }
        .app-title span { color: #C9A9C4; }
        .app-subtitle {
            color: #9C8AA0;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.85rem;
            text-align: center;
            letter-spacing: 0.02em;
            margin-bottom: 2.2rem;
        }

        /* ---------- Nav buttons (Create / Read / Update / Delete) ---------- */
        button[kind="primary"], [data-testid="baseButton-primary"], [data-testid="stBaseButton-primary"] {
            background: #C9A9C4 !important;
            border: 1px solid #C9A9C4 !important;
            color: #201A26 !important;
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 700 !important;
            border-radius: 10px !important;
            letter-spacing: 0.02em;
        }
        button[kind="primary"]:hover, [data-testid="baseButton-primary"]:hover, [data-testid="stBaseButton-primary"]:hover {
            background: #DBC0D6 !important;
            border-color: #DBC0D6 !important;
            color: #201A26 !important;
        }
        button[kind="secondary"], [data-testid="baseButton-secondary"], [data-testid="stBaseButton-secondary"] {
            background: #1F1926 !important;
            border: 1px solid #382E42 !important;
            color: #A996AC !important;
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 600 !important;
            border-radius: 10px !important;
        }
        button[kind="secondary"]:hover, [data-testid="baseButton-secondary"]:hover, [data-testid="stBaseButton-secondary"]:hover {
            border-color: #C9A9C4 !important;
            color: #EDE3E8 !important;
        }
        div.stButton > button { width: 100%; padding: 0.6rem 0.4rem; }

        /* ---------- Card ---------- */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background: #1F1926;
            border: 1px solid #382E42 !important;
            border-radius: 14px !important;
            padding: 6px 6px;
        }
        .card-header {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.15rem;
            font-weight: 700;
            color: #F2E9EE;
            padding: 10px 6px 4px 6px;
        }

        /* ---------- Field labels ---------- */
        .field-label {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.7rem;
            letter-spacing: 0.1em;
            color: #9C8AA0;
            text-transform: uppercase;
            margin: 10px 0 4px 2px;
        }

        /* ---------- Inputs ---------- */
        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea {
            background-color: #17131C !important;
            color: #EDE3E8 !important;
            border: 1px solid #382E42 !important;
            font-family: 'JetBrains Mono', monospace !important;
            border-radius: 8px !important;
        }
        [data-testid="stTextInput"] input:focus,
        [data-testid="stTextArea"] textarea:focus {
            border-color: #C9A9C4 !important;
            box-shadow: 0 0 0 1px #C9A9C4 !important;
        }
        [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
            background-color: #17131C !important;
            border: 1px solid #382E42 !important;
            color: #EDE3E8 !important;
            border-radius: 8px !important;
        }
        [data-testid="stWidgetLabel"] p { color: #9C8AA0 !important; font-size: 0.8rem; }

        /* ---------- Radio (used inside Update) ---------- */
        [data-testid="stRadio"] label { color: #C9BAC7 !important; }

        /* ---------- Alerts ---------- */
        [data-testid="stAlert"] { border-radius: 8px; font-family: 'Inter', sans-serif; }

        /* ---------- Code blocks ---------- */
        [data-testid="stCodeBlock"] { border: 1px solid #382E42; border-radius: 8px; }
        code, pre { font-family: 'JetBrains Mono', monospace !important; }

        /* ---------- Footer ---------- */
        .app-footer {
            text-align: center;
            color: #6B5C71;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.72rem;
            margin-top: 2.4rem;
            letter-spacing: 0.03em;
        }
        .app-footer span { color: #C9A9C4; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------- Header ----------------------------- #

st.markdown('<p class="app-title">File<span>Vault</span></p>', unsafe_allow_html=True)
st.markdown('<p class="app-subtitle">create &middot; read &middot; update &middot; delete &mdash; elegantly</p>', unsafe_allow_html=True)

# ----------------------------- Nav ----------------------------- #

nav_items = [("create", "✦ Create"), ("read", "◎ Read"), ("update", "✎ Update"), ("delete", "✕ Delete")]
cols = st.columns(4)
for col, (key, label) in zip(cols, nav_items):
    with col:
        is_active = st.session_state.active_tab == key
        st.button(label, key=f"nav_{key}", type="primary" if is_active else "secondary",
                   on_click=set_tab, args=(key,))

st.write("")

files = list_files()

# ----------------------------- CREATE ----------------------------- #
if st.session_state.active_tab == "create":
    with st.container(border=True):
        st.markdown('<div class="card-header">✦ Create File</div>', unsafe_allow_html=True)
        st.markdown('<div class="field-label">File Name</div>', unsafe_allow_html=True)
        name = st.text_input("File name", placeholder="e.g. notes.txt", label_visibility="collapsed", key="create_name")
        st.markdown('<div class="field-label">File Content</div>', unsafe_allow_html=True)
        content = st.text_area("Content", placeholder="Start typing...", height=180, label_visibility="collapsed", key="create_content")
        if st.button("Create File", type="primary", use_container_width=True, key="create_submit"):
            if not name.strip():
                st.error("Please enter a file name.")
            else:
                try:
                    path = safe_path(name.strip())
                    if path.exists():
                        st.warning(f"⚠️ A file named **{path.name}** already exists.")
                    else:
                        path.write_text(content)
                        st.success(f"✅ **{path.name}** created successfully!")
                        st.rerun()
                except Exception as err:
                    st.error(f"An error occurred: {err}")

# ----------------------------- READ ----------------------------- #
elif st.session_state.active_tab == "read":
    with st.container(border=True):
        st.markdown('<div class="card-header">◎ Read File</div>', unsafe_allow_html=True)
        if not files:
            st.info("No files available. Create one first.")
        else:
            st.markdown('<div class="field-label">Choose a file</div>', unsafe_allow_html=True)
            choice = st.selectbox("File", [f.name for f in files], label_visibility="collapsed", key="read_choice")
            path = safe_path(choice)
            try:
                text = path.read_text()
                st.code(text if text.strip() else "(empty file)", language=None)
                st.download_button("⬇️ Download", data=text, file_name=path.name, use_container_width=True)
            except Exception as err:
                st.error(f"An error occurred: {err}")

# ----------------------------- UPDATE ----------------------------- #
elif st.session_state.active_tab == "update":
    with st.container(border=True):
        st.markdown('<div class="card-header">✎ Update File</div>', unsafe_allow_html=True)
        if not files:
            st.info("No files available. Create one first.")
        else:
            st.markdown('<div class="field-label">Choose a file</div>', unsafe_allow_html=True)
            choice = st.selectbox("File", [f.name for f in files], label_visibility="collapsed", key="update_choice")
            action = st.radio("Action", ["Rename the file", "Append data", "Overwrite the file"],
                               horizontal=True, label_visibility="collapsed", key="update_action")
            path = safe_path(choice)

            if action == "Rename the file":
                st.markdown('<div class="field-label">New File Name</div>', unsafe_allow_html=True)
                new_name = st.text_input("New name", label_visibility="collapsed", key="update_rename")
                if st.button("Rename", type="primary", use_container_width=True, key="update_rename_btn"):
                    try:
                        if not new_name.strip():
                            st.error("Please enter a new name.")
                        else:
                            new_path = safe_path(new_name.strip())
                            if new_path.exists():
                                st.warning(f"⚠️ A file named **{new_path.name}** already exists.")
                            else:
                                path.rename(new_path)
                                st.success(f"✅ Renamed to **{new_path.name}**")
                                st.rerun()
                    except Exception as err:
                        st.error(f"An error occurred: {err}")

            elif action == "Append data":
                st.markdown('<div class="field-label">Text to Append</div>', unsafe_allow_html=True)
                extra = st.text_area("Append", height=120, label_visibility="collapsed", key="update_append")
                if st.button("Append", type="primary", use_container_width=True, key="update_append_btn"):
                    try:
                        with open(path, "a") as fs:
                            fs.write("\n" + extra)
                        st.success(f"✅ Appended to **{path.name}**")
                        st.rerun()
                    except Exception as err:
                        st.error(f"An error occurred: {err}")

            elif action == "Overwrite the file":
                st.markdown('<div class="field-label">New Content</div>', unsafe_allow_html=True)
                new_content = st.text_area("Overwrite", height=180, label_visibility="collapsed", key="update_overwrite")
                if st.button("Overwrite", type="primary", use_container_width=True, key="update_overwrite_btn"):
                    try:
                        path.write_text(new_content)
                        st.success(f"✅ Overwrote **{path.name}**")
                        st.rerun()
                    except Exception as err:
                        st.error(f"An error occurred: {err}")

# ----------------------------- DELETE ----------------------------- #
elif st.session_state.active_tab == "delete":
    with st.container(border=True):
        st.markdown('<div class="card-header">✕ Delete File</div>', unsafe_allow_html=True)
        if not files:
            st.info("No files available.")
        else:
            st.markdown('<div class="field-label">Choose a file</div>', unsafe_allow_html=True)
            choice = st.selectbox("File", [f.name for f in files], label_visibility="collapsed", key="delete_choice")
            confirm = st.checkbox(f"I understand this will permanently delete **{choice}**.", key="delete_confirm")
            if st.button("Delete File", type="primary", use_container_width=True, disabled=not confirm, key="delete_btn"):
                try:
                    safe_path(choice).unlink()
                    st.success(f"✅ **{choice}** deleted successfully.")
                    st.rerun()
                except Exception as err:
                    st.error(f"An error occurred: {err}")

# ----------------------------- Footer ----------------------------- #

st.markdown(
    f'<p class="app-footer">{len(files)} file(s) in storage &middot; Built with <span>♥</span> using Python &amp; Streamlit &middot; FileVault</p>',
    unsafe_allow_html=True,
)
