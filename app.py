"""
C-Flow Presenter
----------------
Turn any multi-file C project (plus the data files it reads) into a clean,
visual, step-by-step walkthrough you can present.

Run:   streamlit run app.py
"""
import json

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="C-Flow Presenter",
    page_icon="🔷",
    layout="wide",
    initial_sidebar_state="collapsed",
)

CODE_EXT = (".c", ".h")
UPLOAD_TYPES = ["c", "h", "txt", "csv", "tsv", "log", "dat", "json", "ini", "cfg", "md"]

PAGE_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
.stApp, .stMarkdown, .stTextInput input, .stTextArea textarea, .stButton button, .stTabs button {
  font-family: 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif;
}
.stApp {
  background:
    radial-gradient(900px 420px at 92% -8%, #E9EBFF 0, rgba(233,235,255,0) 62%),
    radial-gradient(700px 380px at -5% 105%, #F1F3FF 0, rgba(241,243,255,0) 60%),
    #FAFAFA;
}
header[data-testid="stHeader"] {background: transparent;}
[data-testid="stAppDeployButton"] {display:none;}
footer {visibility: hidden;}
.block-container {padding: 1.1rem 2rem 1rem; max-width: 1240px;}

/* top bar */
.cf-nav {display:flex; align-items:center; justify-content:space-between; padding:.4rem 0 2.2rem;}
.cf-brand {display:flex; align-items:center; gap:.65rem; font-weight:700; font-size:1.08rem; color:#0F172A; letter-spacing:-.01em;}
.cf-logo {width:34px; height:34px; border-radius:11px; background:#4F46E5; display:grid; place-items:center; box-shadow:0 8px 18px -6px rgba(79,70,229,.55);}
.cf-nav small {color:#64748B; font-size:.85rem;}

/* hero */
.cf-eyebrow {display:inline-flex; align-items:center; gap:.5rem; border:1px solid #D9DCF7; background:#fff; color:#4F46E5;
  border-radius:999px; padding:.28rem .8rem; font-size:.78rem; font-weight:600; letter-spacing:.02em;}
.cf-hero h1 {font-size:3rem; line-height:1.06; letter-spacing:-.035em; margin:1rem 0 1rem; color:#0F172A; font-weight:800; padding:0;}
.cf-hero h1 span {color:#4F46E5;}
.cf-hero p {color:#475569; font-size:1.08rem; line-height:1.6; max-width:34rem; margin:0 0 1.6rem;}
.cf-feats {display:grid; gap:.95rem; margin:0 0 1.8rem;}
.cf-feat {display:flex; gap:.85rem; align-items:flex-start;}
.cf-feat .ic {flex:none; width:34px; height:34px; border-radius:10px; background:#EEF0FF; color:#4F46E5; display:grid; place-items:center;}
.cf-feat b {display:block; color:#0F172A; font-size:.97rem; margin-bottom:.1rem;}
.cf-feat span {color:#64748B; font-size:.9rem; line-height:1.45;}

/* mini preview */
.cf-mock {background:#fff; border:1px solid #E5E7EB; border-radius:16px; box-shadow:0 24px 48px -28px rgba(15,23,42,.35); overflow:hidden; max-width:35rem;}
.cf-bar {display:flex; gap:6px; padding:.6rem .8rem; border-bottom:1px solid #EEF0F3; background:#FBFBFC;}
.cf-bar i {width:9px; height:9px; border-radius:50%; background:#E2E5EA; display:block;}
.cf-mp {display:flex; gap:.4rem; padding:.7rem .8rem .2rem; flex-wrap:wrap;}
.cf-mp span {font-size:.72rem; color:#64748B; padding:.22rem .6rem; border-radius:999px; font-weight:500;}
.cf-mp span.on {background:#EEF0FF; color:#4F46E5; border:1px solid #C7CBF5;}
.cf-mb {display:grid; grid-template-columns: 1fr 1.3fr; gap:.9rem; padding:.7rem .8rem .9rem;}
.cf-ml div {height:8px; border-radius:6px; background:#E9ECF1; margin-bottom:.5rem;}
.cf-ml .h {height:12px; width:62%; background:#CBD0F7;}
.cf-ml .s {width:70%;}
.cf-ml .cc {height:56px; border-radius:10px; background:#F4F5F7; border:1px solid #E5E7EB; margin-top:.7rem;}
.cf-mr {display:flex; align-items:center; gap:.35rem;}
.cf-mr .n {flex:1; border:1px solid #E5E7EB; border-radius:10px; padding:.4rem .5rem; font-size:.66rem; color:#334155; font-weight:600; background:#fff;}
.cf-mr .n i {display:block; height:5px; border-radius:4px; background:#EEF0F3; margin-top:.3rem;}
.cf-mr .n.on {border-color:#C7CBF5; box-shadow:0 8px 18px -8px rgba(79,70,229,.45);}
.cf-mr .a {flex:none; width:16px; height:2px; background:#4F46E5; border-radius:2px; position:relative; opacity:.7;}
.cf-mr .a::after {content:""; position:absolute; right:-1px; top:-3px; border-left:6px solid #4F46E5; border-top:4px solid transparent; border-bottom:4px solid transparent;}

/* add-project card */
.st-key-addcard {background:#fff; border:1px solid #E5E7EB; border-radius:22px; padding:1.7rem 1.7rem 1.5rem;
  box-shadow:0 1px 2px rgba(15,23,42,.04), 0 30px 60px -30px rgba(79,70,229,.32);}
.cf-ch {margin:0 0 1rem;}
.cf-ch b {display:block; font-size:1.3rem; letter-spacing:-.02em; color:#0F172A;}
.cf-ch span {color:#64748B; font-size:.92rem;}
[data-testid="stFileUploaderDropzone"] {border:1.5px dashed #C7CBF5; background:#F7F8FF; border-radius:16px; padding:1.7rem 1rem; transition:all .2s;}
[data-testid="stFileUploaderDropzone"]:hover {background:#EEF0FF; border-color:#4F46E5;}
[data-testid="stFileUploaderDropzone"] button {border-radius:10px; border:1px solid #C7CBF5; background:#fff; color:#4F46E5; font-weight:600;}
.st-key-addcard [data-baseweb="tab-list"] {gap:.3rem;}
.st-key-addcard [data-baseweb="tab"] {font-weight:600;}
.st-key-addcard [data-baseweb="tab-highlight"] {background:#4F46E5;}
.st-key-addcard [data-baseweb="tab"][aria-selected="true"] {color:#4F46E5;}
.st-key-addcard textarea {font-family:'JetBrains Mono', ui-monospace, Menlo, monospace; font-size:.84rem; border-radius:12px;}
.st-key-addcard input {border-radius:10px;}
button[data-testid="stBaseButton-primary"], .stButton button[kind="primary"] {
  background:#4F46E5; border:0; color:#fff; border-radius:12px; padding:.7rem 1.4rem; font-weight:600; font-size:1rem;
  box-shadow:0 10px 22px -10px rgba(79,70,229,.7); transition:all .2s;}
button[data-testid="stBaseButton-primary"]:hover {background:#4338CA; transform:translateY(-1px);}
button[data-testid="stBaseButton-primary"]:disabled {background:#C7CBF5; box-shadow:none; transform:none;}
.cf-label {font-size:.74rem; font-weight:700; letter-spacing:.08em; text-transform:uppercase; color:#64748B; margin:1.1rem 0 .45rem;}
.cf-file {display:flex; align-items:center; gap:.75rem; border:1px solid #E5E7EB; border-radius:12px; padding:.55rem .8rem; background:#FBFBFC;}
.cf-file .ic {flex:none; width:30px; height:30px; border-radius:8px; display:grid; place-items:center; background:#EEF0FF; color:#4F46E5;}
.cf-file .ic.d {background:#E8F6F1; color:#0F766E;}
.cf-file .nm {font-family:'JetBrains Mono', ui-monospace, Menlo, monospace; font-weight:600; font-size:.88rem; color:#0F172A; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;}
.cf-file .mt {color:#64748B; font-size:.78rem;}
.cf-file .bd {margin-left:auto; font-size:.68rem; font-weight:700; letter-spacing:.05em; text-transform:uppercase; padding:.15rem .5rem; border-radius:999px; background:#EEF0FF; color:#4F46E5;}
.cf-file .bd.d {background:#E8F6F1; color:#0F766E;}
.cf-todo {display:grid; gap:.5rem; margin:1.1rem 0 0; color:#64748B; font-size:.9rem;}
.cf-todo div {display:flex; align-items:center; gap:.55rem;}
.cf-todo i {width:18px; height:18px; border-radius:50%; border:1.5px solid #CBD0D8; display:grid; place-items:center; font-style:normal; font-size:.7rem; color:#fff;}
.cf-todo .ok i {background:#4F46E5; border-color:#4F46E5;}
.cf-todo .ok {color:#0F172A;}
.cf-foot {text-align:center; color:#94A3B8; font-size:.8rem; margin-top:.9rem;}
</style>
"""

LOGO = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M4 6h6v5H4z M14 13h6v5h-6z M10 8.5h2a2 2 0 0 1 2 2V13"/></svg>')
IC_CODE = ('<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
           'stroke-linecap="round" stroke-linejoin="round"><path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/></svg>')
IC_DOC = ('<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
          'stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM14 3v5h5M9 13h6M9 17h4"/></svg>')
IC_TXT = ('<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
          'stroke-linecap="round" stroke-linejoin="round"><path d="M4 6h16M4 12h10M4 18h14"/></svg>')
IC_FLOW = ('<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
           'stroke-linecap="round" stroke-linejoin="round"><path d="M4 6h6v5H4zM14 13h6v5h-6zM10 8.5h2a2 2 0 0 1 2 2V13"/></svg>')
IC_KEY = ('<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
          'stroke-linecap="round" stroke-linejoin="round"><path d="M4 7a1 1 0 0 1 1-1h14a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1zM8 10h.01M12 10h.01M16 10h.01M8 14h8"/></svg>')

NAV_HTML = ('<div class="cf-nav"><div class="cf-brand"><span class="cf-logo">' + LOGO +
            '</span>C-Flow Presenter</div><small>Nothing is stored. Your files stay in this session.</small></div>')

HERO_HTML = (
    '<div class="cf-hero">'
    '<span class="cf-eyebrow">Made for project demos and viva</span>'
    '<h1>Present your C project, <span>not your code.</span></h1>'
    '<p>Add your source files and the data files they read. C-Flow turns them into a clean, '
    'step-by-step walkthrough that anyone in the room can follow.</p>'
    '<div class="cf-feats">'
    '<div class="cf-feat"><span class="ic">' + IC_TXT + '</span><div><b>Plain-English steps</b>'
    '<span>Every stage explains what happens and why, in words a non-programmer can follow.</span></div></div>'
    '<div class="cf-feat"><span class="ic">' + IC_FLOW + '</span><div><b>See the data move</b>'
    '<span>Files, records and functions are drawn as a diagram that changes with each step.</span></div></div>'
    '<div class="cf-feat"><span class="ic">' + IC_KEY + '</span><div><b>Built for the room</b>'
    '<span>Use the arrow keys to move between steps. Switch to dark mode for a dim projector.</span></div></div>'
    '</div>'
    '<div class="cf-mock"><div class="cf-bar"><i></i><i></i><i></i></div>'
    '<div class="cf-mp"><span class="on">01 Structs</span><span>02 File I/O</span><span>03 Logic</span><span>04 Output</span></div>'
    '<div class="cf-mb"><div class="cf-ml"><div class="h"></div><div></div><div class="s"></div><div class="cc"></div></div>'
    '<div class="cf-mr"><div class="n">data.txt<i></i><i></i></div><div class="a"></div>'
    '<div class="n on">Record<i></i><i></i></div><div class="a"></div><div class="n">load()<i></i></div></div></div></div>'
    '</div>'
)


# ---------------------------------------------------------------- state
def init_state():
    ss = st.session_state
    ss.setdefault("files", [])          # [{"name": str, "content": str}]
    ss.setdefault("project", "My C Project")
    ss.setdefault("presenting", False)
    ss.setdefault("n", 0)               # bumped to reset input widgets


def upsert(name, content):
    name = name.strip()
    if not name:
        return
    for f in st.session_state.files:
        if f["name"] == name:
            f["content"] = content
            return
    st.session_state.files.append({"name": name, "content": content})


def has_code():
    return any(f["name"].lower().endswith(CODE_EXT) for f in st.session_state.files)


def reset_inputs():
    st.session_state.n += 1
    st.rerun()


# ---------------------------------------------------------------- widgets
def add_widgets(prefix):
    n = st.session_state.n
    tab_up, tab_paste = st.tabs(["Upload files", "Paste code"])
    with tab_up:
        ups = st.file_uploader(
            "Drop your .c and .h files, plus any data files they read (.txt, .csv, .log)",
            accept_multiple_files=True,
            type=UPLOAD_TYPES,
            key=f"{prefix}_up_{n}",
        )
        if ups:
            for u in ups:
                upsert(u.name, u.getvalue().decode("utf-8", errors="replace"))
            reset_inputs()
    with tab_paste:
        name = st.text_input("File name", placeholder="main.c   or   rules.txt   or   data.csv",
                             key=f"{prefix}_nm_{n}")
        code = st.text_area("Contents", height=220, key=f"{prefix}_tx_{n}",
                            placeholder="Paste a C source file, or the contents of a data file...")
        if st.button("Add this file", key=f"{prefix}_add_{n}"):
            if name.strip() and code.strip():
                upsert(name, code)
                reset_inputs()
            else:
                st.warning("Give the file a name (for example main.c) and paste its contents.")


def file_rows(prefix):
    for f in list(st.session_state.files):
        is_code = f["name"].lower().endswith(CODE_EXT)
        lines = len([l for l in f["content"].splitlines() if l.strip()])
        c1, c2 = st.columns([9, 1], vertical_alignment="center")
        c1.markdown(
            '<div class="cf-file"><span class="ic%s">%s</span><div><div class="nm">%s</div>'
            '<div class="mt">%d lines</div></div><span class="bd%s">%s</span></div>'
            % ("" if is_code else " d", IC_CODE if is_code else IC_DOC, f["name"], lines,
               "" if is_code else " d", "C code" if is_code else "Data"),
            unsafe_allow_html=True,
        )
        if c2.button("✕", key=f"{prefix}_rm_{f['name']}", help=f"Remove {f['name']}"):
            st.session_state.files = [x for x in st.session_state.files if x["name"] != f["name"]]
            st.rerun()


# ---------------------------------------------------------------- screens
def landing():
    st.markdown(NAV_HTML, unsafe_allow_html=True)
    left, right = st.columns([1.08, 1], gap="large")
    with left:
        st.markdown(HERO_HTML, unsafe_allow_html=True)
    with right:
        with st.container(key="addcard"):
            st.markdown('<div class="cf-ch"><b>Add your project</b>'
                        '<span>Start with your C files. Add the data files they read if there are any.</span></div>',
                        unsafe_allow_html=True)
            add_widgets("land")
            files = st.session_state.files
            if files:
                st.markdown('<div class="cf-label">Your project</div>', unsafe_allow_html=True)
                file_rows("land")
            n_data = sum(1 for f in files if not f["name"].lower().endswith(CODE_EXT))
            st.markdown(
                '<div class="cf-todo"><div class="%s"><i>%s</i>Add at least one C file (.c or .h)</div>'
                '<div class="%s"><i>%s</i>Add the data files it reads (optional)</div></div>'
                % ("ok" if has_code() else "", "✓" if has_code() else "",
                   "ok" if n_data else "", "✓" if n_data else ""),
                unsafe_allow_html=True,
            )
            if files:
                st.markdown('<div class="cf-label">Project name</div>', unsafe_allow_html=True)
                st.text_input("Project name", key="project", label_visibility="collapsed")
            st.write("")
            if st.button("Start presenting  →", type="primary", disabled=not has_code(), use_container_width=True):
                st.session_state.presenting = True
                st.rerun()
            st.markdown('<div class="cf-foot">You can add, remove or rename files any time while presenting.</div>',
                        unsafe_allow_html=True)


def presentation():
    with st.sidebar:
        st.header("Manage Project Files")
        st.text_input("Project name", key="project")
        file_rows("sb")
        add_widgets("sb")
        height = st.slider("Presentation height (px)", 600, 1600, 1000, 20)
        if st.button("Start over"):
            st.session_state.files = []
            st.session_state.presenting = False
            st.rerun()
    st.markdown('<style>.block-container{max-width:100% !important; padding:.6rem .9rem .4rem !important;}</style>',
                unsafe_allow_html=True)
    data = {
        "files": st.session_state.files,
        "project": (st.session_state.project or "").strip() or "C project",
    }
    blob = json.dumps(data).replace("</", "<\\/")
    html = TEMPLATE.replace("__CFLOW_DATA__", blob)
    if hasattr(st, "iframe"):          # newer Streamlit
        st.iframe(html, height=height)
    else:                              # older Streamlit
        components.html(html, height=height, scrolling=True)


def main():
    init_state()
    st.markdown(PAGE_CSS, unsafe_allow_html=True)
    if st.session_state.presenting and has_code():
        presentation()
    else:
        st.session_state.presenting = False
        landing()


# The presentation UI (React, analyzer, styles) lives in this template.
TEMPLATE = r'''<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>C-Flow Presenter</title>

<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap">
<style>
/* Layout concept: a keynote-style stage. Slim header with step pills; left 42% narrative + focused code; right 58% architecture canvas. */
:root{
  --bg:#FAFAFA; --card:#FFFFFF; --line:#E5E7EB; --fg:#0F172A; --fg2:#334155; --muted:#64748B; --soft:#F4F5F7;
  --accent:#4F46E5; --accent-soft:#EEF0FF; --accent-line:#C7CBF5; --edge:#C3C8D3;
  --shadow:0 1px 2px rgba(15,23,42,.04),0 10px 30px -12px rgba(15,23,42,.10);
  --shadow-on:0 1px 2px rgba(79,70,229,.10),0 14px 34px -10px rgba(79,70,229,.28);
  --dot:#E3E6EB; --scrim:rgba(15,23,42,.32);
  --c-kw:#4F46E5; --c-ty:#0F766E; --c-str:#047857; --c-num:#A16207; --c-com:#94A3B8; --c-fn:#3B5BA9; --c-pre:#7C7F9A;
  --font-ui:'Inter',system-ui,-apple-system,'Segoe UI',sans-serif;
  --font-mono:'JetBrains Mono','SF Mono',ui-monospace,Menlo,Consolas,monospace;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --bg:#0E1423; --card:#141B2D; --line:#263049; --fg:#E7EAF3; --fg2:#C3CADB; --muted:#8C97B2; --soft:#1A2238;
  --accent:#8F94F5; --accent-soft:#1F2650; --accent-line:#3B438A; --edge:#3A4666;
  --shadow:0 1px 2px rgba(0,0,0,.35),0 12px 32px -14px rgba(0,0,0,.55);
  --shadow-on:0 1px 2px rgba(0,0,0,.4),0 16px 36px -12px rgba(104,110,230,.45);
  --dot:#202A44; --scrim:rgba(3,6,14,.6);
  --c-kw:#A5AAFA; --c-ty:#6FCFBE; --c-str:#7FD6A6; --c-num:#E0B574; --c-com:#667292; --c-fn:#8FB0F0; --c-pre:#8089B0; color-scheme:dark}}
:root[data-theme="dark"]{
  --bg:#0E1423; --card:#141B2D; --line:#263049; --fg:#E7EAF3; --fg2:#C3CADB; --muted:#8C97B2; --soft:#1A2238;
  --accent:#8F94F5; --accent-soft:#1F2650; --accent-line:#3B438A; --edge:#3A4666;
  --shadow:0 1px 2px rgba(0,0,0,.35),0 12px 32px -14px rgba(0,0,0,.55);
  --shadow-on:0 1px 2px rgba(0,0,0,.4),0 16px 36px -12px rgba(104,110,230,.45);
  --dot:#202A44; --scrim:rgba(3,6,14,.6);
  --c-kw:#A5AAFA; --c-ty:#6FCFBE; --c-str:#7FD6A6; --c-num:#E0B574; --c-com:#667292; --c-fn:#8FB0F0; --c-pre:#8089B0; color-scheme:dark}

/* line colours */
:root{--c-write:#059669;--c-call:#8A94A8;--c-use:#A3ABBE;--c-read:var(--accent)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--c-write:#5FD3A5;--c-call:#7E8AA8;--c-use:#6C7898}}
:root[data-theme="dark"]{--c-write:#5FD3A5;--c-call:#7E8AA8;--c-use:#6C7898}
*{box-sizing:border-box}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--font-ui);font-size:15px;line-height:1.5;-webkit-font-smoothing:antialiased}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:60;background:var(--card)}
button{font:inherit;color:inherit;cursor:pointer}
button:focus-visible,[contenteditable]:focus-visible,input:focus-visible,textarea:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#root{height:100%}
.app{display:flex;flex-direction:column;min-height:100%}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow)}
svg{display:block;flex:none}

/* header */
.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:50;background:var(--card);border-bottom:1px solid var(--line)}
.top-in{display:flex;align-items:center;gap:20px;min-height:64px;padding-block:8px;padding-left:max(20px,env(safe-area-inset-left,0px));padding-right:max(20px,env(safe-area-inset-right,0px))}
.brand{display:flex;align-items:center;gap:10px;flex:none;min-width:0}
.logo{width:28px;height:28px;border-radius:9px;background:var(--accent);color:#fff;display:grid;place-items:center}
.brand-name{font-weight:600;letter-spacing:-.01em}
.brand-sep{width:1px;height:18px;background:var(--line)}
.proj{color:var(--muted);font-weight:500;max-width:160px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.pills{flex:1;min-width:0;display:flex;gap:6px;align-items:center;overflow-x:auto;scrollbar-width:none;padding:2px}
.pills::-webkit-scrollbar{display:none}
.pill{flex:none;display:flex;align-items:center;gap:8px;border:1px solid transparent;background:transparent;border-radius:999px;padding:7px 14px 7px 9px;color:var(--muted);font-size:13.5px;font-weight:500;transition:background .25s,color .25s,border-color .25s}
.pill:hover{background:var(--soft);color:var(--fg)}
.pn{font-family:var(--font-mono);font-size:11px;font-weight:500;background:var(--soft);border-radius:999px;padding:2px 7px;transition:inherit}
.pill.done .pn{color:var(--accent)}
.pill.on{background:var(--accent-soft);color:var(--accent);border-color:var(--accent-line)}
.pill.on .pn{background:var(--accent);color:#fff}
.tools{display:flex;gap:8px;flex:none;align-items:center}
.ibtn{width:36px;height:36px;border-radius:10px;border:1px solid var(--line);background:var(--card);display:grid;place-items:center;color:var(--fg2);transition:background .2s}
.ibtn:hover:not(:disabled){background:var(--soft)}
.ibtn:disabled{opacity:.4;cursor:default}
.btn{display:inline-flex;align-items:center;gap:8px;border-radius:10px;border:1px solid var(--line);background:var(--card);padding:8px 14px;font-size:13.5px;font-weight:500;transition:background .2s}
.btn:hover{background:var(--soft)}
.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}
.btn.primary:hover{filter:brightness(1.08);background:var(--accent)}
.ghost{display:inline-flex;align-items:center;gap:6px;border:0;background:transparent;color:var(--accent);font-size:13px;font-weight:500;padding:6px 8px;border-radius:8px}
.ghost:hover{background:var(--accent-soft)}

/* stage layout */
.stage{flex:1;width:100%;max-width:1100px;margin:0 auto;display:flex;flex-direction:column;gap:20px;padding-block:24px 40px;padding-left:max(20px,env(safe-area-inset-left,0px));padding-right:max(20px,env(safe-area-inset-right,0px))}
.left{display:flex;flex-direction:column;gap:16px;min-width:0;animation:rise .5s cubic-bezier(.2,.8,.2,1)}
.right{min-width:0;min-height:0}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}

/* summary card */
.sum{padding:22px 26px 20px}
.sum-top{display:flex;justify-content:space-between;align-items:center;gap:12px}
.eyebrow{font-size:12px;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:var(--accent)}
.hint{display:flex;align-items:center;gap:6px;color:var(--muted);font-size:12px}
.sum h1{font-size:26px;line-height:1.15;letter-spacing:-.022em;margin:8px 0 16px;font-weight:600;text-wrap:balance}
.lbl{font-size:11.5px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);margin:0 0 6px}
.editable{max-width:75ch;font-size:15.5px;line-height:1.65;color:var(--fg2);margin:0 0 14px;padding:4px 8px;margin-left:-8px;margin-right:-8px;border-radius:8px;outline:none;transition:background .15s,box-shadow .15s;white-space:pre-wrap}
.editable:hover{background:var(--soft)}
.editable:focus{background:var(--accent-soft);box-shadow:0 0 0 1.5px var(--accent-line)}
.chips{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.chip{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);background:var(--soft);border-radius:999px;padding:4px 11px 4px 9px;font-family:var(--font-mono);font-size:12px;color:var(--fg2)}
.chip svg{color:var(--accent)}
.reset{border:0;background:transparent;color:var(--accent);font-size:12px;font-weight:500;padding:2px 4px}

/* code card */
.code{display:flex;flex-direction:column;min-height:0}
.code-h{display:flex;align-items:center;gap:10px;padding:10px 12px 10px 16px;border-bottom:1px solid var(--line)}
.fpill{display:inline-flex;align-items:center;gap:7px;font-family:var(--font-mono);font-size:12.5px;font-weight:500;color:var(--fg2)}
.fpill svg{color:var(--muted)}
.range{font-size:12px;color:var(--muted)}
.grow{flex:1}
.code-b{padding:14px 0;overflow-x:auto;font-family:var(--font-mono);font-size:13.5px;line-height:1.75}
.code-b.scroll{max-height:60vh;overflow-y:auto}
.cl{display:flex;min-width:max-content;padding-right:20px;transition:opacity .2s}
.cl.dim{opacity:.5}
.cl.key{background:var(--accent-soft);box-shadow:inset 2px 0 0 var(--accent)}
.ln{width:46px;flex:none;text-align:right;padding-right:16px;color:var(--c-com);user-select:none;font-size:12px}
.lt{white-space:pre;color:var(--fg2)}
.gapl .lt{color:var(--c-com)}
.sp{height:12px}
.k-kw{color:var(--c-kw);font-weight:500}.k-ty{color:var(--c-ty)}.k-str{color:var(--c-str)}.k-num{color:var(--c-num)}
.k-com{color:var(--c-com);font-style:italic}.k-fn{color:var(--c-fn)}.k-pre{color:var(--c-pre)}


/* input / output panels */
.io{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0 0 22px}
.io>div{border:1px solid var(--line);border-radius:12px;padding:12px 14px 10px;background:var(--soft);min-width:0}
.io .lbl{margin:0 0 6px}
.io .sc{font-weight:500;letter-spacing:0;text-transform:none;color:var(--muted)}
.ioi{display:flex;align-items:flex-start;gap:9px;font-size:13.5px;line-height:1.35;padding:4px 0;color:var(--fg)}
.ioi svg{color:var(--accent);margin-top:1px}
.ioi small{display:block;color:var(--muted);font-size:11.5px;font-family:var(--font-mono);overflow-wrap:anywhere}
.io .none{color:var(--muted);font-size:13px;padding:4px 0}
.legend{display:inline-flex;align-items:center;gap:7px;font-size:12px;color:var(--muted)}
.legend i{width:12px;height:12px;border-radius:3px;background:var(--accent-soft);box-shadow:inset 2px 0 0 var(--accent)}
.pv.tight{padding:3px 12px}
@media (max-width:560px){.io{grid-template-columns:1fr}}

.iostrip{display:flex;flex-direction:column;gap:8px;margin:0 0 20px;padding:12px 14px;background:var(--soft);border:1px solid var(--line);border-radius:12px}
.ior{display:flex;gap:12px;align-items:flex-start}
.iol{flex:none;width:72px;padding-top:5px;font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.ioc{display:flex;flex-wrap:wrap;gap:6px;min-width:0}
.iochip{display:inline-flex;align-items:center;gap:6px;max-width:100%;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:3px 10px 3px 8px;font-size:12.5px;color:var(--fg)}
.iochip svg{color:var(--accent)}
.iochip em{font-style:normal;font-family:var(--font-mono);font-size:11px;color:var(--muted);max-width:150px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.iomore,.ionone{font-size:12px;color:var(--muted);padding:4px 2px}
.left>.card{flex:none}
.nh.solo .ntag{display:none}
/* canvas */
.panel{position:relative;border-radius:16px;border:1px solid var(--line);background-color:var(--card);background-image:radial-gradient(var(--dot) 1px,transparent 1px);background-size:22px 22px;box-shadow:var(--shadow);display:flex;overflow:auto}
.panel-in{margin:auto;padding:44px 20px 20px}
.badge{position:absolute;top:14px;left:16px;z-index:3;display:flex;gap:8px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:5px 12px;font-size:12px;color:var(--fg2);box-shadow:var(--shadow)}
.badge b{color:var(--accent);font-family:var(--font-mono);font-weight:600}
.keys{position:absolute;bottom:12px;right:16px;font-size:11.5px;color:var(--muted);z-index:3}
.world{position:relative;transform-origin:0 0;transition:transform .4s ease}
.node{position:absolute;animation:nodein .5s cubic-bezier(.2,.8,.2,1) backwards;transition:left .55s cubic-bezier(.2,.8,.2,1),top .55s cubic-bezier(.2,.8,.2,1),box-shadow .35s,border-color .35s,opacity .35s;cursor:pointer;z-index:1;background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.node.on{border-color:var(--accent-line);box-shadow:var(--shadow-on)}
.nh.solo{border-bottom:0}
.nh{display:flex;align-items:center;gap:8px;padding:0 12px;height:44px;border-bottom:1px solid var(--line)}
.nh svg{color:var(--accent)}
.nname{font-family:var(--font-mono);font-size:13.5px;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.ntag{margin-left:auto;font-size:10.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:600;white-space:nowrap}
.pv{padding:8px 12px}
.prow{height:22px;line-height:22px;font-family:var(--font-mono);font-size:12px;color:var(--fg2);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.prow.hd{color:var(--muted)}
.more{height:26px;line-height:22px;padding:0 12px;font-size:11.5px;color:var(--muted)}
.node.missing{border-style:dashed}
.srow{display:flex;align-items:center;gap:8px;height:24px;padding:0 12px;font-family:var(--font-mono);font-size:12.5px}
.srow .t{color:var(--c-ty);min-width:38px}.srow .n{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.srow .b{color:var(--muted);font-size:11px}
.proc{display:flex;flex-direction:column;justify-content:center;padding:0 14px;border-radius:18px}
.proc .l1{display:flex;align-items:center;gap:8px}
.proc .sub{font-size:12px;color:var(--muted);margin-left:24px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.proc .nn{font-family:var(--font-mono);font-size:11px;color:var(--muted);margin-left:auto;background:var(--soft);padding:1px 7px;border-radius:999px}
.colh{position:absolute;top:6px;font-size:10.5px;letter-spacing:.09em;text-transform:uppercase;color:var(--muted);font-weight:600}
.edges{position:absolute;left:0;top:0;pointer-events:none;overflow:visible;z-index:0}
.edge{animation:fadein .6s ease backwards;transition:opacity .35s}
.edge.quiet .base{stroke:var(--edge);stroke-width:1.3}
.edge .base{fill:none;stroke:var(--edge);stroke-width:1.6}
.edge.on .base{stroke:var(--accent);stroke-width:2;opacity:.45}
.edge .flow{fill:none;stroke:var(--accent);stroke-width:2.8;stroke-linecap:round;stroke-dasharray:1 11;animation:flow 1s linear infinite}
.elab rect{fill:var(--card);stroke:var(--line)}.elab text{fill:var(--muted);font:500 10.5px var(--font-mono)}
.edge.on .elab rect{stroke:var(--accent-line)}.edge.on .elab text{fill:var(--accent)}
@keyframes flow{to{stroke-dashoffset:-12}}
@keyframes nodein{from{opacity:0;transform:translateY(10px) scale(.97)}to{opacity:1;transform:none}}
@keyframes fadein{from{opacity:0}to{opacity:1}}
.empty{margin:auto;text-align:center;color:var(--muted);padding:40px;max-width:420px}

/* drawer */
.scrim{position:fixed;inset:0;background:var(--scrim);opacity:0;pointer-events:none;transition:opacity .3s;z-index:70}
.scrim.open{opacity:1;pointer-events:auto}
.drawer{position:fixed;top:0;right:0;bottom:0;width:min(580px,100vw);background:var(--card);border-left:1px solid var(--line);z-index:80;display:flex;flex-direction:column;transform:translateX(104%);visibility:hidden;transition:transform .4s cubic-bezier(.2,.8,.2,1),visibility 0s .4s;box-shadow:-20px 0 50px -20px rgba(0,0,0,.25);padding-top:env(safe-area-inset-top,0px)}
.drawer.open{transform:none;visibility:visible;transition:transform .4s cubic-bezier(.2,.8,.2,1),visibility 0s}
.dh{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;padding:22px 24px 14px}
.dh h2{margin:0 0 4px;font-size:20px;letter-spacing:-.015em;font-weight:600}
.dh p{margin:0;color:var(--muted);font-size:13.5px}
.db{flex:1;min-height:0;overflow-y:auto;padding:4px 24px 16px;display:flex;flex-direction:column;gap:14px}
.fld{display:flex;flex-direction:column;gap:6px}
.fld label{font-size:12px;font-weight:600;color:var(--muted);letter-spacing:.05em;text-transform:uppercase}
.inp{width:100%;border:1px solid var(--line);background:var(--bg);color:var(--fg);border-radius:10px;padding:9px 12px;font:inherit;font-size:14px}
.flist{display:flex;flex-direction:column;gap:6px}
.frow{display:flex;align-items:center;gap:10px;border:1px solid var(--line);border-radius:10px;padding:8px 8px 8px 12px;background:var(--bg);text-align:left;width:100%}
.frow.sel{border-color:var(--accent-line);background:var(--accent-soft)}
.frow .fn{font-family:var(--font-mono);font-size:13px;font-weight:500;flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.frow .ft{font-size:11px;color:var(--muted);text-transform:uppercase;letter-spacing:.06em}
.frow .x{border:0;background:transparent;color:var(--muted);padding:4px;border-radius:6px;display:grid;place-items:center}
.frow .x:hover{background:var(--soft);color:var(--fg)}
.acts{display:flex;gap:8px;flex-wrap:wrap}
.ta{width:100%;min-height:260px;resize:vertical;border:1px solid var(--line);background:var(--bg);color:var(--fg);border-radius:10px;padding:12px;font-family:var(--font-mono);font-size:12.5px;line-height:1.6;white-space:pre;overflow:auto}
.df{display:flex;justify-content:space-between;gap:10px;padding:14px 24px;padding-bottom:max(14px,env(safe-area-inset-bottom,0px));border-top:1px solid var(--line);flex-wrap:wrap}

@media (max-width:1000px){
  .top-in{flex-wrap:wrap;gap:10px}
  .pills{order:3;flex-basis:100%}
  .tools{margin-left:auto}
  .btn .bt{display:none}
  .panel{height:560px}
  .sum{padding:20px}
  .sum h1{font-size:24px}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}

/* designed lines */
.edge{--ec:var(--c-read)}
.edge.k-write{--ec:var(--c-write)}.edge.k-call{--ec:var(--c-call)}.edge.k-use{--ec:var(--c-use)}
.edge .halo{fill:none;stroke:var(--card);stroke-width:6;opacity:.9}
.edge .base{fill:none;stroke:var(--ec);stroke-width:1.7;opacity:.5;transition:opacity .25s,stroke-width .25s}
.edge.k-call .base{stroke-dasharray:5 5}
.edge.on .base{stroke:var(--ec);stroke-width:2.1;opacity:.9}
.edge.hot .base{stroke-width:2.8;opacity:1}
.edge .flow{fill:none;stroke:var(--ec);stroke-width:3;stroke-linecap:round;stroke-dasharray:1 12;animation:flow 1s linear infinite}
.edge .port{fill:var(--card);stroke:var(--ec);stroke-width:1.8}
.mk{fill:var(--c-read)}.mk-write{fill:var(--c-write)}.mk-call{fill:var(--c-call)}.mk-use{fill:var(--c-use)}
.edge.dim{opacity:.22}.edge.fade{opacity:.12}
.edge.on .elab rect{stroke:var(--ec)}.edge.on .elab text{fill:var(--ec)}
/* clickable boxes */
.node:hover{border-color:var(--accent-line)}
.node.dim{opacity:.35}.node.fade{opacity:.3}
.node.sel{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft),var(--shadow-on)}
.node.nomore{cursor:default}
.cv{display:flex;flex-direction:column;gap:16px;min-width:0}
.seg{position:absolute;top:12px;right:14px;z-index:4;display:flex;background:var(--soft);border:1px solid var(--line);border-radius:10px;padding:3px;gap:2px}
.seg button{border:0;background:transparent;padding:5px 12px;border-radius:8px;font-size:12.5px;font-weight:500;color:var(--muted)}
.seg button.on{background:var(--card);color:var(--accent);box-shadow:0 1px 2px rgba(15,23,42,.14)}
.legend2{position:absolute;left:16px;bottom:12px;right:16px;z-index:3;display:flex;gap:14px;align-items:center;font-size:11.5px;color:var(--muted);flex-wrap:wrap}
.legend2 span{display:inline-flex;align-items:center;gap:6px}
.lg{width:18px;height:0;border-top:2.5px solid var(--c-read);display:inline-block}
.lg.write{border-color:var(--c-write)}.lg.call{border-top-style:dashed;border-color:var(--c-call)}
.hintc{margin-left:auto}
.elab{pointer-events:all;cursor:pointer}
.elab:hover rect{fill:var(--accent-soft)}
/* clickable code + explanation */
.cl.click{cursor:pointer}.cl.click:hover{background:var(--soft)}
.cl.sel{background:var(--accent-soft);box-shadow:inset 3px 0 0 var(--accent)}
.cl.rel{background:var(--soft)}
.tip{font-size:12px;color:var(--muted)}
.explain{border-top:1px solid var(--line);padding:14px 18px 16px;background:var(--soft);border-radius:0 0 16px 16px}
.ex-h{display:flex;align-items:center;gap:10px;font-size:12.5px;color:var(--muted);margin-bottom:8px}
.ex-h b{color:var(--accent);font-weight:600}
.ex-code{font-family:var(--font-mono);font-size:12.5px;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:8px 10px;margin-bottom:10px;overflow-x:auto;white-space:pre;color:var(--fg2)}
.explain p{margin:0 0 4px;font-size:15px;line-height:1.55;color:var(--fg);max-width:75ch}
.ibtn.sm{width:28px;height:28px;border-radius:8px}
/* details card */
.detail{padding:20px 22px 22px;animation:rise .35s cubic-bezier(.2,.8,.2,1)}
.dh2{display:flex;align-items:center;gap:10px}
.dh2 svg{color:var(--accent)}
.dh2 b{font-size:18px;font-family:var(--font-mono);letter-spacing:-.01em}
.dtag{font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);background:var(--soft);border-radius:999px;padding:2px 9px}
.dlead{font-size:15.5px;line-height:1.6;color:var(--fg2);margin:10px 0 16px;max-width:75ch}
.dgrid{display:grid;grid-template-columns:1fr 1.15fr;gap:18px}
.dgrid.one{grid-template-columns:1fr}
.dfacts{display:flex;flex-direction:column;gap:10px;min-width:0}
.dfact{display:grid;grid-template-columns:92px 1fr;gap:10px;align-items:start;font-size:13.5px}
.dk{font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);padding-top:3px}
.dv{display:flex;flex-wrap:wrap;gap:6px;color:var(--fg);min-width:0;overflow-wrap:anywhere}
.dchip{border:1px solid var(--line);background:var(--soft);border-radius:999px;padding:2px 10px;font-family:var(--font-mono);font-size:12px;color:var(--accent)}
.dchip:hover{background:var(--accent-soft);border-color:var(--accent-line)}
.dbox{min-width:0;border:1px solid var(--line);border-radius:12px;padding:12px 0 6px;background:var(--bg)}
.dbox .lbl{padding:0 14px}
.dcode{max-height:300px;overflow:auto;font-family:var(--font-mono);font-size:12.5px;line-height:1.7;padding-bottom:6px}
.drows{padding:0 14px 8px}
.dfields{padding:0 14px 8px;display:flex;flex-direction:column;gap:8px}
.dfield{display:grid;grid-template-columns:auto auto 1fr;gap:2px 10px;align-items:baseline;font-size:12.5px}
.dfield .t{font-family:var(--font-mono);color:var(--c-ty)}.dfield .n{font-family:var(--font-mono);font-weight:600}.dfield .s{color:var(--muted);grid-column:1/-1}
@media (max-width:760px){.dgrid{grid-template-columns:1fr}.tip{display:none}}
</style>
</head><body><div id="root"></div>
<script id="cflow-data" type="application/json">__CFLOW_DATA__</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/react/18.3.1/umd/react.production.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/react-dom/18.3.1/umd/react-dom.production.min.js"></script>
<script>(function(){
const {useState,useMemo,useEffect,useLayoutEffect,useRef}=React;
const h=React.createElement;
let _uid=0; const uid=()=>'f'+(++_uid);

/* ---------- C analyzer ---------- */
const isCode=n=>/\.(c|h)$/i.test(n);
const baseName=p=>String(p).split(/[\\/]/).pop().toLowerCase();
const CTRL=new Set(['if','while','for','switch','return','sizeof','else','do']);

function scan(src){
  const A=[],B=[];let mode=0,q='';
  for(let i=0;i<src.length;i++){
    const c=src[i],d=src[i+1];
    if(mode===1){if(c==='\n'){mode=0;A.push(c);B.push(c);}else{A.push(' ');B.push(' ');}continue;}
    if(mode===2){if(c==='*'&&d==='/'){A.push('  ');B.push('  ');i++;mode=0;}else{const x=c==='\n'?'\n':' ';A.push(x);B.push(x);}continue;}
    if(mode===3){
      if(c==='\\'&&i+1<src.length){A.push(' ',d==='\n'?'\n':' ');B.push(c,d);i++;}
      else if(c===q||c==='\n'){mode=0;A.push(c);B.push(c);}
      else{A.push(' ');B.push(c);}
      continue;}
    if(c==='/'&&d==='/'){mode=1;A.push('  ');B.push('  ');i++;continue;}
    if(c==='/'&&d==='*'){mode=2;A.push('  ');B.push('  ');i++;continue;}
    if(c==='"'||c==="'"){mode=3;q=c;}
    A.push(c);B.push(c);
  }
  return {clean:A.join(''),nc:B.join('')};
}
function parseFile(file){
  const src=file.content.replace(/\r\n?/g,'\n');
  const {clean,nc}=scan(src);
  const depth=new Int32Array(clean.length+1);let d=0;
  const starts=[0];
  for(let i=0;i<clean.length;i++){
    depth[i]=d;const c=clean[i];
    if(c==='{')d++;else if(c==='}')d=Math.max(0,d-1);
    else if(c==='\n')starts.push(i+1);
  }
  const lineOf=idx=>{let lo=0,hi=starts.length-1;while(lo<hi){const m=(lo+hi+1)>>1;if(starts[m]<=idx)lo=m;else hi=m-1;}return lo+1;};
  return {name:file.name,lines:src.split('\n'),cleanLines:clean.split('\n'),clean,nc,depth,lineOf};
}
function findClose(s,open){let d=0;for(let i=open;i<s.length;i++){if(s[i]==='{')d++;else if(s[i]==='}'){d--;if(d===0)return i;}}return s.length-1;}
function splitTop(s){const out=[];let d=0,cur='';for(const c of s){if(c==='('||c==='[')d++;if(c===')'||c===']')d--;if(c===','&&d===0){out.push(cur);cur='';}else cur+=c;}if(cur.trim())out.push(cur);return out;}
const BASE={char:1,short:2,int:4,unsigned:4,long:8,float:4,double:8,bool:1,_Bool:1,size_t:8,time_t:8,int8_t:1,uint8_t:1,int16_t:2,uint16_t:2,int32_t:4,uint32_t:4,int64_t:8,uint64_t:8,'long long':8,'long double':16};
function evalNum(s,defs,lv=0){s=String(s).trim();if(/^\d+$/.test(s))return parseInt(s,10);if(defs[s]!=null&&lv<4)return evalNum(defs[s],defs,lv+1);return null;}
function parseDecl(s){const m=/^(.*?[\s*])(\w+)\s*((?:\[[^\]]*\])*)\s*$/.exec(s.trim());return m?{type:m[1].replace(/\s+\*/g,' *').trim(),name:m[2],dims:m[3]}:{type:s.trim(),name:'',dims:''};}
function parseFields(body,defs){
  const fields=[];
  body.split(';').map(x=>x.replace(/\s+/g,' ').trim()).filter(Boolean).forEach(piece=>{
    if(piece.includes('(')){fields.push({type:piece,name:'',dims:'',bytes:null,align:1});return;}
    const parts=splitTop(piece);const first=parseDecl(parts[0]);const baseT=first.type.replace(/[\s*]+$/,'');
    const all=[first].concat(parts.slice(1).map(p=>{const m=/^\s*(\**)\s*(\w+)\s*((?:\[[^\]]*\])*)\s*$/.exec(p);return m?{type:baseT+(m[1]?' '+m[1]:''),name:m[2],dims:m[3]}:{type:baseT,name:p.trim(),dims:''};}));
    all.forEach(f=>{
      const isPtr=/\*/.test(f.type);const bt=f.type.replace(/\b(const|struct|volatile|enum)\b/g,'').replace(/\*/g,'').replace(/\s+/g,' ').trim();
      const el=isPtr?8:(bt.replace(/^unsigned |^signed /,'')||'int');
      let base=isPtr?8:(BASE[bt]!=null?BASE[bt]:BASE[el]);
      if(!isPtr&&base==null&&/^(unsigned|signed)$/.test(bt))base=4;
      let mult=1,ok=base!=null;
      (f.dims.match(/\[[^\]]*\]/g)||[]).forEach(dm=>{const v=evalNum(dm.slice(1,-1),defs);if(v==null)ok=false;else mult*=v;});
      fields.push({type:f.type,name:f.name,dims:f.dims,bytes:ok?base*mult:null,align:ok?Math.min(base,8):1});
    });
  });
  return fields;
}
function structSize(fields){
  let off=0,mx=1;
  for(const f of fields){if(f.bytes==null)return null;off=Math.ceil(off/f.align)*f.align+f.bytes;mx=Math.max(mx,f.align);}
  return Math.ceil(off/mx)*mx;
}
const fnRe=/(^|\n)[ \t]*((?:[A-Za-z_]\w*[ \t*]+)+)([A-Za-z_]\w*)[ \t]*\(((?:[^()]|\([^()]*\))*)\)\s*\{/g;
const OPS=['fopen','fgets','fscanf','fprintf','fputs','fread','fwrite','fgetc','fputc','getline','fclose'];

function analyze(files){
  const code=files.filter(f=>isCode(f.name)).map(parseFile);
  const data=files.filter(f=>!isCode(f.name));
  const defs={},defLines={};
  code.forEach(p=>{const re=/^[ \t]*#[ \t]*define[ \t]+(\w+)[ \t]+(.+?)[ \t]*$/gm;let m;while((m=re.exec(p.nc))){defs[m[1]]=m[2];(defLines[p.name]=defLines[p.name]||[]).push(p.lineOf(m.index));}});
  const codeByName={};code.forEach(p=>{codeByName[p.name]=p;});
  const allNc=code.map(p=>p.nc).join('\n');
  const structs=[],funcs=[];
  code.forEach(p=>{
    const add=(m,name,tag,body)=>{
      if(p.depth[m.index]!==0)return;
      const fields=parseFields(body,defs);
      structs.push({id:'struct:'+name,name,tag,file:p.name,start:p.lineOf(m.index),end:p.lineOf(m.index+m[0].length-1),fields,size:structSize(fields)});
    };
    let m;const r1=/typedef\s+struct\s*(\w*)\s*\{([^{}]*)\}\s*(\w+)\s*(?:,[^;]*)?;/g;
    while((m=r1.exec(p.clean)))add(m,m[3],m[1]||m[3],m[2]);
    const r2=/\bstruct\s+(\w+)\s*\{([^{}]*)\}\s*;/g;
    while((m=r2.exec(p.clean)))add(m,m[1],m[1],m[2]);
    fnRe.lastIndex=0;
    while((m=fnRe.exec(p.clean))){
      const ls=m.index+m[1].length,name=m[3];
      if(p.depth[ls]!==0||CTRL.has(name)||/^(return|else|do|case|typedef)\b/.test(m[2].trim()))continue;
      const open=m.index+m[0].length-1,close=findClose(p.clean,open);
      fnRe.lastIndex=close+1;
      const params=splitTop(m[4]).map(s=>{const x=/(\w+)\s*(?:\[[^\]]*\])*\s*$/.exec(s.trim());return x?x[1]:'';}).filter(x=>x&&x!=='void');
      funcs.push({name,file:p.name,p,start:p.lineOf(ls),end:p.lineOf(close),ret:m[2].trim(),paramText:m[4],params,
        cl:p.clean.slice(ls,close+1),body:p.clean.slice(open,close+1),nc:p.nc.slice(ls,close+1),nameIdx:m.index+m[0].indexOf(name),reads:[],writes:[]});
    }
  });
  structs.sort((a,b)=>a.file===b.file?a.start-b.start:0);
  funcs.forEach(f=>{
    f.calls=funcs.filter(g=>g!==f&&new RegExp('\\b'+g.name+'\\s*\\(').test(f.body)).map(g=>({n:g.name,i:f.body.search(new RegExp('\\b'+g.name+'\\s*\\('))})).sort((a,b)=>a.i-b.i).map(x=>x.n);
    const usedIn=(s,t)=>new RegExp('\\b'+s.name+'\\b'+(s.tag!==s.name?'|\\b'+s.tag+'\\b':'')).test(t);
    f.structs=structs.filter(s=>usedIn(s,f.cl));
    f.loadStructs=structs.filter(s=>usedIn(s,f.paramText));
    f.ops=OPS.filter(n=>new RegExp('\\b'+n+'\\s*\\(').test(f.cl));
    const fp=[...f.nc.matchAll(/\bfprintf\s*\(\s*(\w+)/g)];
    if(fp.length&&fp.every(x=>/^(stderr|stdout)$/.test(x[1])))f.ops=f.ops.filter(o=>o!=='fprintf');
    f.fopens=[...f.nc.matchAll(/\bfopen\s*\(\s*([^,()]+?)\s*,\s*"([^"]*)"\s*\)/g)].map(x=>({arg:x[1],mode:x[2]}));
    const outs=new Set(),ins=new Set();
    if(/\bprintf\s*\(/.test(f.cl))outs.add('printf');
    if(/\bputs\s*\(/.test(f.cl))outs.add('puts');
    if(/\bputchar\s*\(/.test(f.cl))outs.add('putchar');
    if(/\bperror\s*\(/.test(f.cl))outs.add('perror');
    [...f.nc.matchAll(/\b(fprintf|fputs|fputc)\s*\(\s*(?:stdout|stderr)\b/g)].forEach(x=>outs.add(x[1]));
    ['scanf','gets','getchar','scanf_s','gets_s'].forEach(n=>{if(new RegExp('\\b'+n+'\\s*\\(').test(f.cl))ins.add(n);});
    if(/\bfgets\s*\((?:[^()]|\([^()]*\))*,\s*stdin\s*\)/.test(f.nc))ins.add('fgets');
    if(/\bfscanf\s*\(\s*stdin\b/.test(f.nc))ins.add('fscanf');
    if(/\bf?getc\s*\(\s*stdin\b/.test(f.nc))ins.add('getc');
    f.stdoutOps=[...outs];f.stdinOps=[...ins];
    f.args=f.name==='main'&&/\b(argv|argc)\b/.test(f.body);
    f.prints=[];
    [...f.nc.matchAll(/\b(?:printf|puts)\s*\(\s*"((?:\\.|[^"\\])*)"/g)].forEach(x=>{
      let t=x[1].replace(/\\[nt]/g,' ').replace(/%[-+ #0-9.]*[a-zA-Z]/g,'…').replace(/[=\-*#_~]{3,}/g,' ').replace(/\s+/g,' ').trim();
      if(t&&(t.match(/[A-Za-z]/g)||[]).length>=3&&!f.prints.includes(t))f.prints.push(t.length>22?t.slice(0,21).trim()+'…':t);
    });
    f.prints=f.prints.slice(0,3);
    const rl=[...f.cl.matchAll(/\breturn\s+(-?\d+)\s*;/g)];f.retLit=rl.length?rl[rl.length-1][1]:null;
  });
  const strOf=(v)=>{const m=/^"([^"]*)"$/.exec(String(v).trim());return m?m[1]:null;};
  function resolve(arg,fn,lv){
    arg=arg.trim();const lit=strOf(arg);if(lit!=null)return [lit];
    if(!/^\w+$/.test(arg)||lv>2)return [];
    if(defs[arg]!=null){const s=strOf(defs[arg]);if(s!=null)return [s];if(/^\w+$/.test(defs[arg].trim()))return resolve(defs[arg],fn,lv+1);}
    const asg=new RegExp('\\b'+arg+'\\b[^=;(){}"\\n]*=\\s*"([^"]*)"');
    const am=asg.exec(fn.nc)||asg.exec(allNc);if(am)return [am[1]];
    const idx=fn.params.indexOf(arg);if(idx<0)return [];
    const out=[];
    code.forEach(p=>{const re=new RegExp('\\b'+fn.name+'\\s*\\(','g');let m;
      while((m=re.exec(p.nc))){
        if(p===fn.p&&m.index===fn.nameIdx)continue;
        let d=1,j=m.index+m[0].length;const st=j;
        while(j<p.nc.length&&d>0){if(p.nc[j]==='(')d++;else if(p.nc[j]===')')d--;j++;}
        const a=splitTop(p.nc.slice(st,j-1))[idx];
        if(a)resolve(a,fn,lv+1).forEach(x=>{if(!out.includes(x))out.push(x);});
      }});
    return out;
  }
  funcs.forEach(f=>{
    f.fopens.forEach(o=>{let names=resolve(o.arg,f,0);if(!names.length)names=['(user-chosen file)'];if(/[wa+]/.test(o.mode))names.forEach(n=>f.writes.push(n));if(/r|\+/.test(o.mode))names.forEach(n=>f.reads.push(n));f.mode=o.mode;});
    const fileCtx=f.fopens.length>0||/\bFILE\s*\*/.test(f.cl);
    const rOps=fileCtx&&f.ops.some(o=>/^(fgets|fscanf|fread|fgetc|getline)$/.test(o)),wOps=fileCtx&&f.ops.some(o=>/^(fprintf|fputs|fwrite|fputc)$/.test(o));
    if(f.name==='main')f.kind='main';
    else if(f.writes.length||(!f.reads.length&&wOps))f.kind='save';
    else if(f.reads.length||rOps)f.kind='load';
    else if(/score|risk|rate|rank|verdict|classif|predict|decide|evaluat|grade|calc|compute/i.test(f.name))f.kind='score';
    else f.kind='analyze';
    f.asEdge=f.kind==='load'&&f.reads.length>0&&f.loadStructs.length>0;
  });
  {
    const PH='(user-chosen file)';
    const used=new Set();funcs.forEach(f=>f.reads.concat(f.writes).forEach(n=>{if(n!==PH)used.add(baseName(n));}));
    const free=data.filter(d=>!used.has(baseName(d.name)));
    if(free.length===1)funcs.forEach(f=>{f.reads=f.reads.map(n=>n===PH?free[0].name:n);f.writes=f.writes.map(n=>n===PH?free[0].name:n);});
  }
  const fm={};
  const touch=(lit,role)=>{if(lit==='(user-chosen file)')return;const key=baseName(lit);let x=fm[key];if(!x){const pv=data.find(d=>baseName(d.name)===key);x=fm[key]={key,name:pv?pv.name:String(lit).split(/[\\/]/).pop(),provided:!!pv,content:pv?pv.content:'',reads:false,writes:false};}if(role==='r')x.reads=true;else x.writes=true;};
  funcs.forEach(f=>{f.reads.forEach(l=>touch(l,'r'));f.writes.forEach(l=>touch(l,'w'));});
  data.forEach(d=>{const k=baseName(d.name);if(!fm[k])fm[k]={key:k,name:d.name,provided:true,content:d.content,reads:false,writes:false,unused:true};});
  const fileNodes=Object.values(fm).map(x=>{
    const ls=x.content.replace(/\r/g,'').split('\n').filter(l=>l.trim()!=='');
    return {...x,role:x.unused?'unused':x.reads&&x.writes?'inout':x.writes?'out':'in',preview:ls.slice(0,3),total:ls.length,header:/\.csv$/i.test(x.name)};
  });
  return {structs,funcs,fileNodes,defs,defLines,codeByName,hasCode:code.length>0};
}

/* ---------- Stages ---------- */
const CAP=6;
const KEY_RE=/\b(fopen|fgets|fscanf|fprintf|fputs|fread|fwrite|fclose|getline|printf|scanf|puts|gets|getchar|putchar|perror)\s*\(/;
const joinList=a=>a.length<=1?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1];
const countLines=t=>t.replace(/\r/g,'').split('\n').filter(l=>l.trim()!=='').length;

function lineScore(t,first,last,n,st){
  if(first)return 1000;if(last)return st?900:-1;
  let s=0;
  if(KEY_RE.test(t))s+=30;
  if(/\bfopen\s*\(/.test(t))s+=20;
  if(/\b(strstr|strtok|strcmp|strncmp|strchr|tolower|toupper|qsort|strcpy|strncpy|malloc|free|sscanf|strftime)\s*\(/.test(t))s+=22;
  if(/\breturn\b/.test(t))s+=20;
  if(/\b(for|while)\b/.test(t))s+=16;
  if(/\bif\b|\belse\b/.test(t))s+=12;
  if(/->|\./.test(t))s+=6;
  if(/[^=!<>]=[^=]/.test(t))s+=5;
  if(/\+=|\+\+/.test(t))s+=6;
  if(/NULL/.test(t))s+=4;
  return s-n/10000;
}
function buildRows(model,units,fullUnits,markKeys,cap=CAP){
  units=units.slice(0,Math.max(1,Math.floor(cap/3)));
  const cands=units.map(u=>{
    const p=model.codeByName[u.file],arr=[];
    for(let n=u.start;n<=u.end;n++){
      const c=(p.cleanLines[n-1]||'').trim();
      if(!c)continue;
      if((c==='{'||c==='}')&&n!==u.end&&n!==u.start)continue;
      arr.push({n,score:lineScore(c,n===u.start,n===u.end,n,u.struct)});
    }
    return arr;
  });
  const lens=cands.map(c=>c.length);let alloc=lens.slice();
  let sum=lens.reduce((a,b)=>a+b,0);
  if(sum>cap){
    while(sum>cap){let mi=-1,mv=3;alloc.forEach((v,i)=>{if(v>3&&v>=mv){mv=v;mi=i;}});if(mi<0)break;alloc[mi]--;sum--;}
  }
  const sel=new Set();
  cands.forEach((c,i)=>{c.slice().sort((a,b)=>b.score-a.score).slice(0,alloc[i]).forEach(x=>sel.add(units[i].file+':'+x.n));});
  const mk=(file,n,ess)=>{const p=model.codeByName[file];return {type:'code',n,file,text:(p.lines[n-1]||'').replace(/\t/g,'    '),essential:ess,key:markKeys&&KEY_RE.test(p.cleanLines[n-1]||'')};};
  const compact=[];
  units.forEach((u,i)=>{
    let skipped=false,any=false;
    cands[i].forEach(c=>{
      if(sel.has(u.file+':'+c.n)){if(skipped&&any)compact.push({type:'gap'});compact.push(mk(u.file,c.n,true));skipped=false;any=true;}
      else skipped=true;
    });
    if(i<units.length-1)compact.push({type:'sep'});
  });
  const full=[];
  fullUnits.forEach((u,i)=>{
    for(let n=u.start;n<=u.end;n++)full.push(mk(u.file,n,sel.has(u.file+':'+n)));
    if(i<fullUnits.length-1)full.push({type:'sep'});
  });
  const files=[...new Set(units.map(u=>u.file))];
  const lo=Math.min(...units.map(u=>u.start)),hi=Math.max(...units.map(u=>u.end));
  return {compact,full,fileLabel:files.join(', '),range:files.length===1?'Lines '+lo+'–'+hi:''};
}
function plainName(n){return n.replace(/([a-z])([A-Z])/g,'$1 $2').replace(/_+/g,' ').trim().toLowerCase();}
function describeFn(f){
  const t=f.cl,o=[];
  if(/\b(tolower|toupper)\s*\(/.test(t))o.push('makes the text lowercase so capital letters do not matter');
  if(/\bstrtok\s*\(/.test(t))o.push('splits text into separate words');
  if(/\b(strstr|strchr)\s*\(/.test(t))o.push('looks for known words or patterns in the text');
  if(/\b(strcmp|strncmp|strcasecmp)\s*\(/.test(t))o.push('compares pieces of text');
  if(/\bqsort\s*\(/.test(t))o.push('sorts the records');
  if(/\b(malloc|calloc|realloc)\s*\(/.test(t))o.push('reserves memory for new data');
  if(/\bfree\s*\(/.test(t))o.push('gives memory back when it is finished');
  if(/\+=/.test(t)&&o.length<2)o.push('adds things up');
  if(f.stdinOps.length&&o.length<2)o.push('asks the user to type something');
  if(f.stdoutOps.length&&o.length<2)o.push('shows something on screen');
  if(o.length)return o.slice(0,2).join(' and ');
  return 'handles the "'+plainName(f.name)+'" step';
}
const top=(fs,n)=>fs.length<=n?fs:fs.slice().sort((a,b)=>(b.end-b.start)-(a.end-a.start)).slice(0,n).sort((a,b)=>a.start-b.start);
const lc=(model,key)=>{const f=model.fileNodes.find(x=>x.key===key);return f&&f.provided?countLines(f.content):null;};


function ioPhrases(f){
  const p=[];
  if(f.stdinOps.length)p.push('asks the user to type something');
  if(f.args)p.push('reads options given when the program is launched');
  if(f.stdoutOps.length)p.push('shows '+(f.prints.length?joinList(f.prints.slice(0,2).map(s=>'"'+s+'"'))+' ':'messages ')+'on screen');
  return p;
}
const consoleSent=fs=>fs.filter(f=>f.stdinOps.length||f.args).slice(0,2).map(f=>' '+f.name+'() also '+joinList(ioPhrases(f).filter(x=>!/on screen$/.test(x)))+'.').join('');
function ioOf(model,fs,ex){
  const inputs=[],outputs=[];
  const nm=l=>{const k=baseName(l);const x=model.fileNodes.find(y=>y.key===k);return x?x.name:String(l).split(/[\\/]/).pop();};
  const kb=[...new Set(fs.flatMap(f=>f.stdinOps))];
  if(kb.length)inputs.push({t:'kbd',n:'Keyboard',d:kb.join(' · ')});
  if(fs.some(f=>f.args))inputs.push({t:'args',n:'Command-line arguments',d:'argc · argv'});
  const seenR=new Set(),seenW=new Set();
  fs.forEach(f=>{
    f.reads.forEach(r=>{if(r==='(user-chosen file)')return;const n=nm(r);if(seenR.has(n))return;seenR.add(n);inputs.push({t:'file',n,d:f.ops.filter(o=>/^(fgets|fscanf|fread|fgetc|getline)$/.test(o)).join(' · ')||'read'});});
    f.writes.forEach(r=>{if(r==='(user-chosen file)')return;const n=nm(r);if(seenW.has(n))return;seenW.add(n);outputs.push({t:'file',n,d:f.ops.filter(o=>/^(fprintf|fputs|fwrite|fputc)$/.test(o)).join(' · ')||'write'});});
  });
  if(ex.params){const ps=[...new Set(fs.filter(f=>f.name!=='main').flatMap(f=>f.params))];if(ps.length)inputs.push({t:'param',n:'Parameters',d:ps.slice(0,4).join(', ')+(ps.length>4?' +'+(ps.length-4)+' more':'')});}
  const co=[...new Set(fs.flatMap(f=>f.stdoutOps))];
  if(co.length){const pr=[...new Set(fs.flatMap(f=>f.prints))].slice(0,2);outputs.push({t:'console',n:'Console',d:co.join(' · ')+(pr.length?' · '+pr.map(s=>'"'+s+'"').join(', '):'')});}
  if(ex.ret){const rt=[...new Set(fs.filter(f=>f.name!=='main').map(f=>f.ret.replace(/\b(static|inline|extern)\b/g,'').replace(/\s+/g,' ').trim()).filter(t=>t&&t!=='void'))];if(rt.length)outputs.push({t:'ret',n:'Return value',d:rt.slice(0,3).join(', ')});}
  if(ex.exit){const m=fs.find(f=>f.name==='main');if(m&&m.retLit!=null)outputs.push({t:'ret',n:'Exit code',d:m.retLit});}
  return {inputs,outputs};
}

function buildStages(model,project){
  const {structs,funcs}=model;const out=[];
  const K=k=>funcs.filter(f=>f.kind===k);
  const mk=o=>out.push({funcNames:[],structNames:[],chips:[],keyLines:false,...o});
  const unitsOf=fs=>fs.map(f=>({file:f.file,start:f.start,end:f.end}));
  const fname=k=>{const x=model.fileNodes.find(y=>y.key===k);return x?x.name:(k==='(user-chosen file)'?'a file chosen at runtime':k);};
  const nmOf=l=>[...new Set(l.map(baseName))].map(fname);
  const nullCheck=f=>{const m=/(\w+)\s*=\s*fopen\s*\(/.exec(f.nc);return !!m&&new RegExp('\\b'+m[1]+'\\s*==\\s*NULL|!\\s*'+m[1]+'\\b').test(f.nc);};
  const fc=s=>s.fields.length+(s.fields.length===1?' field':' fields');
  if(structs.length){
    const units=structs.map(s=>({file:s.file,start:s.start,end:s.end,struct:true}));
    const full=[...new Set(units.map(u=>u.file))].map(file=>{
      const us=units.filter(u=>u.file===file);let st=Math.min(...us.map(u=>u.start));
      const dl=(model.defLines[file]||[]).filter(l=>l<st);if(dl.length)st=Math.min(st,...dl);
      return {file,start:st,end:Math.max(...us.map(u=>u.end))};
    });
    const names=structs.map(s=>s.name);
    const ex=structs[0].fields.filter(x=>x.name).slice(0,2).map(x=>x.name);
    const uc=structs.map(s=>funcs.filter(f=>f.structs.includes(s)).length);const show=new Set(structs.map((s,i)=>i).sort((a,b)=>uc[b]-uc[a]).slice(0,4));
    mk({kind:'blueprint',pill:'Structs',title:'Data Blueprints',structNames:names,
      chips:names.map(n=>({t:'struct',n})),snippet:buildRows(model,units.filter((u,i)=>show.has(i)),full,false,8),
      what:project+' starts by deciding what information it needs to remember. It sets up '+structs.length+' kind'+(structs.length>1?'s':'')+' of record: '+joinList(structs.map(s=>s.name+' ('+fc(s)+')'))+'. Think of each one as a blank form with labelled boxes'+(ex.length?', for example a '+structs[0].name+' has boxes called "'+ex.join('" and "')+'"':'')+'.',
      why:'Everything else in the program fills in or reads these forms, so it helps to see them first. Once you know what '+joinList(structs.slice(0,2).map(s=>'a '+s.name))+(structs.length>1?' hold':' holds')+', the rest is easy to follow.'});
  }
  const loads=K('load');
  if(loads.length){
    const seenC=new Set();
    const sents=loads.map(f=>{
      const nm=nmOf(f.reads);
      const how=f.ops.includes('fgets')?'one line at a time':f.ops.includes('fscanf')?'piece by piece':f.ops.includes('fread')?'in chunks':'bit by bit';
      const counts=[...new Set(f.reads.map(baseName))].filter(k=>!seenC.has(k)).map(k=>{seenC.add(k);return lc(model,k);}).filter(x=>x!=null);
      return f.name+'() opens '+(nm.length?joinList(nm):'a file')+' and reads it '+how+'.'+(f.loadStructs.length&&/load|read|parse|import|init|fill|get/i.test(f.name)?' Each piece is stored as a '+joinList(f.loadStructs.map(s=>s.name))+' in memory, so the rest of the program can use it quickly.':'')+(nullCheck(f)?' If the file is missing, the program says so and stops instead of crashing.':'')+(counts.length?' Right now the file has '+counts[0]+' lines.':'');
    });
    const chips=[];loads.forEach(f=>{[...new Set(f.reads.map(baseName))].forEach(k=>{const x=model.fileNodes.find(y=>y.key===k);chips.push({t:'file',n:fname(k)});});f.loadStructs.forEach(s=>chips.push({t:'struct',n:s.name}));});
    mk({kind:'load',pill:'File I/O',title:'Loading External Files',funcNames:loads.map(f=>f.name),structNames:[...new Set(loads.flatMap(f=>f.loadStructs.map(s=>s.name)))],chips,keyLines:true,
      snippet:buildRows(model,unitsOf(top(loads,3)),unitsOf(top(loads,3)),true),what:sents.join(' ')+consoleSent(loads),
      why:'Keeping rules and data in separate files means you can change them without touching the code. This step turns the raw text in those files into organised records the program can work with.'});
  }
  const an=K('analyze'),anT=top(an,4);
  if(an.length){
    const pat=an.some(f=>/token|pars|lex|match|pattern/i.test(f.name));
    mk({kind:'analyze',pill:pat?'Analysis':'Logic',title:pat?'Pattern & Token Analysis':'Core Processing Logic',funcNames:an.map(f=>f.name),
    structNames:[...new Set(an.flatMap(f=>f.structs.map(s=>s.name)))],chips:an.map(f=>({t:'fn',n:f.name+'()'})),
    snippet:buildRows(model,unitsOf(anT),unitsOf(anT),true),
    what:'Now the program gets to work on the data. '+joinList(anT.map(f=>f.name+'() '+describeFn(f)))+(an.length>anT.length?', and '+(an.length-anT.length)+' more small helper'+(an.length-anT.length===1?'':'s')+' do similar jobs':'')+'.'+consoleSent(anT),
    why:'Each helper does just one job, so each one is easy to explain, test and reuse.'});
  }
  const sc=K('score');
  if(sc.length){
    const sents=sc.slice(0,2).map(f=>{
      const th=[...new Set([...f.cl.matchAll(/(?:score|total|risk|points|rating)\w*\s*(>=|<=|>|<)\s*(\d+)/g)].map(m=>m[2]))].sort((a,b)=>b-a);
      const rs=structs.find(s=>new RegExp('\\b'+s.name+'\\b').test(f.ret));
      const labels=[...new Set([...f.nc.matchAll(/"([A-Z][A-Z_ ]{2,14})"/g)].map(m=>m[1]))].slice(0,4);
      return f.name+'() makes the final call. '+(f.calls.length?'It first asks '+joinList(f.calls.map(c=>c+'()'))+' for evidence, then ':'It ')+(th.length?'turns the total into a label using cut-off scores ('+th.join(' and ')+')'+(labels.length?', such as '+joinList(labels):''):'adds the evidence up into a single score')+(rs?'. The answer is handed back as a '+rs.name+'.':'.');
    });
    mk({kind:'score',pill:'Scoring',title:sc.some(f=>/risk/i.test(f.name))?'Risk Scoring Engine':'Scoring & Decisions',funcNames:sc.map(f=>f.name),structNames:[...new Set(sc.flatMap(f=>f.structs.map(s=>s.name)))],
      chips:sc.map(f=>({t:'fn',n:f.name+'()'})),snippet:buildRows(model,unitsOf(top(sc,3)),unitsOf(top(sc,3)),true),what:sents.join(' ')+consoleSent(sc),
      why:'Many small clues are combined into one score. That makes every result explainable: you can always point to what pushed the score up or down.'});
  }
  const sv=K('save');
  if(sv.length){
    const sents=sv.map(f=>{
      const nm=nmOf(f.writes);
      const app=/a/.test(f.mode||''),ws=/w/.test(f.mode||'');
      const c=f.writes.length?lc(model,baseName(f.writes[0])):null;
      return f.name+'() saves its results to '+(nm.length?joinList(nm):'a file')+'. '+(app?'It adds a new line at the end each time, so older entries are never lost.':ws?'It starts the file fresh each time, replacing what was there before.':'')+' When it is done it closes the file.'+(c!=null&&app?' The file already has '+c+' lines from earlier runs.':'');
    });
    const chips=[];sv.forEach(f=>{chips.push({t:'fn',n:f.name+'()'});[...new Set(f.writes.map(baseName))].forEach(k=>{const x=model.fileNodes.find(y=>y.key===k);chips.push({t:'file',n:fname(k)});});});
    const logish=sv.some(f=>f.writes.some(w=>/log|history|audit/i.test(w)));
    mk({kind:'save',pill:logish?'Logging':'Output',title:logish?'Saving Audit Logs':'Saving Results to Files',funcNames:sv.map(f=>f.name),structNames:[...new Set(sv.flatMap(f=>f.structs.map(s=>s.name)))],chips,keyLines:true,
      snippet:buildRows(model,unitsOf(top(sv,3)),unitsOf(top(sv,3)),true),what:sents.join(' ')+consoleSent(sv),
      why:logish?'A saved history lets you check later what the program decided and when. That is useful for fixing problems and for showing your work.':'Saving to a file keeps the results after the program ends, so anyone can open the file and check them.'});
  }
  const mn=K('main');
  if(mn.length){
    const f=mn[0];
    const mrd=[...new Set(f.reads.map(baseName))],mwr=[...new Set(f.writes.map(baseName))];
    const phr=ioPhrases(f);
    const own=(mrd.length?' It also reads '+joinList(mrd.map(fname))+' directly.':'')+(mwr.length?' It also writes to '+joinList(mwr.map(fname))+' directly.':'');
    const base=f.calls.length?'main() is where the program starts. It runs the steps in this order: '+joinList(f.calls.map(c=>c+'()'))+'.':'main() is where the program starts.';
    const iot=phr.length?' It '+joinList(phr)+'.':'';
    const ret=f.retLit!=null?' When it finishes it returns '+f.retLit+(f.retLit==='0'?', the standard way of saying "everything went fine".':'.'):'';
    mk({kind:'main',pill:'main()',title:f.calls.length?'Putting It All Together':'Program Entry Point',funcNames:['main'],chips:f.calls.map(c=>({t:'fn',n:c+'()'})),
      snippet:buildRows(model,unitsOf(mn),unitsOf(mn),true),
      what:base+iot+own+ret,
      why:f.calls.length?'This is the whole story in one view: where data comes in, what happens to it, and where the results end up.':'Every C program begins at main(), so this is the starting point of the whole program.'});
  }
  out.forEach((s,i)=>{
    s.num=String(i+1).padStart(2,'0');s.id=s.kind;s.userTypes=structs.map(x=>x.name);
    const whole=s.kind==='blueprint'||s.kind==='main';
    const fs=whole?funcs:funcs.filter(f=>s.funcNames.includes(f.name));
    s.io=s.kind==='blueprint'?null:ioOf(model,fs,whole?{exit:true}:{params:s.kind!=='load',ret:true});
    s.ioScope=whole?'whole program':'this stage';
  });
  return out;
}

/* ---------- Details on click + plain-English line explanations ---------- */
function plainType(f){
  const t=String(f.type||'').replace(/\b(const|unsigned|signed|struct|volatile)\b/g,'').replace(/\s+/g,' ').trim();
  const arr=String(f.dims||'').match(/\[[^\]]*\]/g)||[];
  const sz=arr.length?arr[arr.length-1].slice(1,-1):'';
  if(/\bchar\b/.test(t)&&!/\*/.test(t)&&arr.length)return 'text, up to '+(sz||'a fixed number of')+' characters';
  if(/\*/.test(t))return 'points to another value in memory';
  if(arr.length)return 'a list of '+arr.map(a=>a.slice(1,-1)).join(' × ')+' '+t+' values';
  if(/^(int|long|short|size_t|time_t)/.test(t)||/int\d+_t/.test(t))return 'a whole number';
  if(/^(float|double)/.test(t))return 'a decimal number';
  if(/^char$/.test(t))return 'a single character';
  if(/^(bool|_Bool)$/.test(t))return 'true or false';
  return 'a '+t+' record';
}
const lowerFirst=s=>s?s.charAt(0).toLowerCase()+s.slice(1):s;
function fnLead(f,model){
  const nmOfs=l=>[...new Set(l.map(baseName))].map(k=>{const x=model.fileNodes.find(y=>y.key===k);return x?x.name:k;});
  if(f.name==='main')return 'The starting point of the program.'+(f.calls.length?' It runs '+joinList(f.calls.map(c=>c+'()'))+' in order.':'');
  if(f.kind==='load'){const nm=nmOfs(f.reads);return 'Opens '+(nm.length?joinList(nm):'a file')+' and reads it'+(f.loadStructs.length?', turning the lines into '+joinList(f.loadStructs.map(s=>s.name))+' records':'')+'.';}
  if(f.kind==='save'){const nm=nmOfs(f.writes);return 'Saves results to '+(nm.length?joinList(nm):'a file')+(/a/.test(f.mode||'')?', adding to the end each time':'')+'.';}
  if(f.kind==='score')return 'Makes the final decision from the evidence'+(f.calls.length?' gathered by '+joinList(f.calls.map(c=>c+'()')):'')+'.';
  const d=describeFn(f);return d.charAt(0).toUpperCase()+d.slice(1)+'.';
}
function codeLines(model,file,a,b,max){
  const p=model.codeByName[file];if(!p)return [];const out=[];
  for(let n=a;n<=b&&out.length<max;n++)out.push({n,text:(p.lines[n-1]||'').replace(/\t/g,'    ')});
  return out;
}
function detailFor(id,model){
  if(!id)return null;
  const i=id.indexOf(':'),kind=id.slice(0,i),key=id.slice(i+1);
  const fnList=fs=>fs.map(f=>({label:f.name+'()',id:'fn:'+f.name}));
  const fileItems=l=>[...new Set(l.map(baseName))].filter(k=>model.fileNodes.some(x=>x.key===k)).map(k=>({label:model.fileNodes.find(x=>x.key===k).name,id:'file:'+k}));
  if(kind==='fn'){
    const f=model.funcs.find(x=>x.name===key);if(!f)return null;
    const callers=model.funcs.filter(g=>g.calls.includes(f.name));
    const facts=[];
    const pt=f.paramText.replace(/\s+/g,' ').trim();
    facts.push({k:'Takes in',v:(pt&&pt!=='void')?pt:'nothing'});
    const rt=f.ret.replace(/\b(static|inline|extern)\b/g,'').replace(/\s+/g,' ').trim();
    facts.push({k:'Gives back',v:rt==='void'?'nothing':rt+(f.name==='main'&&f.retLit!=null?' (exit code '+f.retLit+')':'')});
    if(f.calls.length)facts.push({k:'Calls',items:f.calls.map(c=>({label:c+'()',id:'fn:'+c}))});
    if(callers.length)facts.push({k:'Called by',items:fnList(callers)});
    const rd=fileItems(f.reads),wr=fileItems(f.writes);
    if(rd.length)facts.push({k:'Reads',items:rd});
    if(wr.length)facts.push({k:'Writes',items:wr});
    if(f.stdinOps.length)facts.push({k:'Keyboard',v:'reads what the user types ('+f.stdinOps.join(', ')+')'});
    if(f.stdoutOps.length)facts.push({k:'Screen',v:'prints with '+f.stdoutOps.join(', ')+(f.prints.length?' · "'+f.prints[0]+'"':'')});
    if(f.structs.length)facts.push({k:'Works with',items:f.structs.map(s=>({label:s.name,id:s.id}))});
    facts.push({k:'Where',v:f.file+' · lines '+f.start+'–'+f.end});
    return {id,icon:'flow',title:f.name+'()',tag:'function',lead:fnLead(f,model),facts,box:{kind:'code',title:'Its code',lines:codeLines(model,f.file,f.start,f.end,60)}};
  }
  if(kind==='file'){
    const x=model.fileNodes.find(y=>y.key===key);if(!x)return null;
    const rd=model.funcs.filter(f=>f.reads.map(baseName).includes(key)),wr=model.funcs.filter(f=>f.writes.map(baseName).includes(key));
    const lead={in:'Data the program reads. The code never changes it.',out:'A file the program creates or adds to.',inout:'The program reads this file and also writes to it.',unused:'Provided, but no code opens it.'}[x.role];
    const facts=[{k:'Lines',v:x.provided?String(x.total):'not provided yet'}];
    if(rd.length)facts.push({k:'Read by',items:fnList(rd)});
    if(wr.length)facts.push({k:'Written by',items:fnList(wr)});
    if(x.header&&x.preview[0])facts.push({k:'Columns',v:x.preview[0]});
    const rows=x.provided?x.content.replace(/\r/g,'').split('\n').filter(l=>l.trim()!=='').slice(0,12):[];
    return {id,icon:'doc',title:x.name,tag:{in:'input file',out:'output file',inout:'input and output',unused:'unused file'}[x.role],lead,facts,
      box:{kind:'rows',title:x.provided?'What is inside (first '+rows.length+' lines)':'Not provided',rows:x.provided?rows:['Add this file in Manage Project Files to see its contents.']}};
  }
  if(kind==='struct'){
    const s=model.structs.find(x=>x.name===key);if(!s)return null;
    const users=model.funcs.filter(f=>f.structs.includes(s));
    const facts=[];
    if(s.size!=null)facts.push({k:'Size',v:s.size+' bytes in memory'});
    if(users.length)facts.push({k:'Used by',items:fnList(users)});
    facts.push({k:'Defined in',v:s.file+' · lines '+s.start+'–'+s.end});
    return {id,icon:'table',title:s.name,tag:'record',lead:'A blank form the program fills in and passes around, with '+s.fields.length+' labelled box'+(s.fields.length===1?'':'es')+'.',facts,
      box:{kind:'fields',title:'Its boxes',fields:s.fields.filter(f=>f.name).map(f=>({type:f.type,name:f.name+f.dims,say:plainType(f),bytes:f.bytes}))}};
  }
  if(kind==='io'){
    const info={
      stdin:{icon:'kbd',title:'Keyboard input',lead:'Text the user types while the program is running.',pick:f=>f.stdinOps.length,ops:f=>f.stdinOps},
      args:{icon:'args',title:'Command-line arguments',lead:'Options typed after the program name when it is launched (argc and argv).',pick:f=>f.args,ops:f=>[]},
      stdout:{icon:'console',title:'Console output',lead:'Everything the program shows on the screen.',pick:f=>f.stdoutOps.length,ops:f=>f.stdoutOps}}[key];
    if(!info)return null;
    const users=model.funcs.filter(info.pick);
    const facts=[{k:'Used by',items:fnList(users)}];
    const ops=[...new Set(users.flatMap(info.ops))];
    if(ops.length)facts.push({k:'Functions',v:ops.join(', ')});
    const pr=[...new Set(users.flatMap(f=>key==='stdout'?f.prints:[]))].slice(0,5);
    return {id,icon:info.icon,title:info.title,tag:key==='stdout'?'output':'input',lead:info.lead,facts,
      box:pr.length?{kind:'rows',title:'Messages it shows',rows:pr.map(s=>'"'+s+'"')}:null};
  }
  return null;
}

function explainLine(model,file,n){
  const p=model.codeByName[file];if(!p)return null;
  if(!p.ncLines)p.ncLines=p.nc.split('\n');
  const raw=(p.lines[n-1]||'').trim(),nc=(p.ncLines[n-1]||'').trim(),cl=(p.cleanLines[n-1]||'').trim();
  if(!raw)return null;
  const fn=model.funcs.find(f=>f.file===file&&n>=f.start&&n<=f.end)||null;
  const out=(say,jump)=>({say,jump:jump||null,fn:fn?fn.name:null,text:raw});
  const cond=s=>{const m=/\(([\s\S]*)\)/.exec(s);const c=(m?m[1]:s).replace(/\s+/g,' ').trim();return c.length>64?c.slice(0,63)+'…':c;};
  let m;
  if(!nc&&/^(\/\/|\/\*|\*)/.test(raw))return out('A comment: a note for human readers. The computer ignores it.');
  if((m=/^#\s*include\s*[<"]([^>"]+)[>"]/.exec(nc))){
    const w={'stdio.h':'input and output (printing and reading files)','string.h':'text helpers such as copying and comparing','stdlib.h':'memory and general helpers','ctype.h':'checks on single characters, such as upper or lower case','time.h':'date and time','math.h':'maths functions'};
    return out('Brings in '+m[1]+(w[m[1]]?', which provides '+w[m[1]]:'')+'.');
  }
  if((m=/^#\s*define\s+(\w+)\s+(.+)$/.exec(nc)))return out('Gives the name '+m[1]+' to the value '+m[2].trim()+', so it can be changed in one place.');
  const st=model.structs.find(s=>s.file===file&&n>=s.start&&n<=s.end);
  if(st){
    if(n===st.start&&/typedef|struct/.test(cl)&&st.start!==st.end)return out('Starts the definition of '+st.name+', a blank form with '+st.fields.length+' labelled boxes.');
    const fld=st.fields.find(f=>f.name&&new RegExp('\\b'+f.name+'\\b').test(cl));
    if(fld)return out('A box called "'+fld.name+'" that holds '+plainType(fld)+'.');
    if(n===st.end)return out('Ends the definition of '+st.name+'.');
  }
  if(fn&&n===fn.start&&!/^(if|for|while)\b/.test(cl))return out('Starts the function '+fn.name+'(). '+fnLead(fn,model));
  if(fn&&n===fn.end&&cl==='}')return out('Ends the function '+fn.name+'().');
  if(/\bfopen\s*\(/.test(nc)){
    const mm=/fopen\s*\(\s*([^,]+?)\s*,\s*"([^"]*)"/.exec(nc);const mode=mm?mm[2]:'';
    const verb=/^r/.test(mode)?'reading':/^a/.test(mode)?'adding to the end of it':/^w/.test(mode)?'writing (anything already there is replaced)':'use';
    let what='a file';if(mm){const a=mm[1].trim();const lit=/^"([^"]*)"$/.exec(a);const d=model.defs[a];const dl=d&&/^"([^"]*)"$/.exec(d.trim());what=lit?lit[1]:dl?dl[1]:'the file named by '+a;}
    return out('Opens '+what+' for '+verb+'. The result is a file handle the next lines use, or NULL if the file cannot be opened.');
  }
  if(/\bfclose\s*\(/.test(nc))return out('Closes the file, so everything is saved and the file is released.');
  if(/\bfgets\s*\(/.test(nc)&&!/\b(while|if)\b/.test(cl))return out(/stdin/.test(nc)?'Reads one line that the user typed.':'Reads the next line of the file into a text buffer.');
  if((m=/\b(f|s)scanf\s*\(\s*[^,]+,\s*"([^"]*)"/.exec(nc))&&!/\b(while|if)\b/.test(cl)){
    const specs=[...m[2].matchAll(/%\*?\d*(\[[^\]]*\]|l?[a-zA-Z])/g)].map(x=>x[1]);
    const d=specs.map(s=>/^\[\^(.)/.test(s)?'text up to "'+s.charAt(2)+'"':/^l?d$|^l?u$|^i$/.test(s)?'a whole number':/f$/.test(s)?'a decimal number':s==='s'?'a word':s==='c'?'a character':'a value');
    return out('Picks '+(d.length?joinList(d):'values')+' out of '+(m[1]==='s'?'the text':'the file')+' using the pattern "'+m[2]+'" and stores them in variables.');
  }
  if((m=/\bfprintf\s*\(\s*(\w+)/.exec(nc))&&!/\b(while|if)\b/.test(cl))return out(/^(stdout|stderr)$/.test(m[1])?'Shows a formatted message on screen.':'Writes one formatted line into the file.');
  if((m=/\b(printf|puts)\s*\(\s*"((?:\\.|[^"\\])*)"/.exec(nc))&&!/\b(while|if)\b/.test(cl)){const t=m[2].replace(/\\[nt]/g,' ').replace(/%[-+ #0-9.]*[a-zA-Z]/g,'…').replace(/\s+/g,' ').trim();return out('Shows "'+(t.length>46?t.slice(0,45)+'…':t)+'" on screen.');}
  if(/\bscanf\s*\(/.test(nc)&&!/\b(while|if)\b/.test(cl))return out('Waits for the user to type a value and stores it in a variable.');
  if(/\bperror\s*\(/.test(nc))return out('Prints a system message explaining why something failed.');
  const lib=[[/\bstrtok\s*\(/,'Splits text into separate pieces at the separator characters.'],[/\bstrstr\s*\(/,'Checks whether one piece of text appears inside another.'],[/\bstrn?cmp\s*\(/,'Compares two pieces of text. 0 means they are the same.'],[/\bstrn?cpy\s*\(/,'Copies text into a variable.'],[/\bstrlen\s*\(/,'Counts the characters in a piece of text.'],[/\bstrchr\s*\(/,'Looks for a single character inside text.'],[/\b(tolower|toupper)\s*\(/,'Changes a letter to lower case or upper case.'],[/\b(malloc|calloc|realloc)\s*\(/,'Reserves memory for data that grows while the program runs.'],[/\bfree\s*\(/,'Gives reserved memory back.'],[/\bqsort\s*\(/,'Sorts the list.'],[/\bstrftime\s*\(/,'Turns the time into readable text.'],[/\btime\s*\(/,'Gets the current time.'],[/\b(memset|memcpy)\s*\(/,'Fills or copies a block of memory.'],[/\b(atoi|atof|strtol)\s*\(/,'Turns text into a number.']];
  if(!/^(if|while|for|else)\b/.test(cl)){for(const [re,say] of lib)if(re.test(nc))return out(say);}
  if(/^else\s+if\b/.test(cl))return out('Otherwise, checks another condition: '+cond(nc||cl)+'.');
  if(/^else\b/.test(cl))return out('Otherwise, runs this block instead.');
  if(/^if\b/.test(cl)){
    if(/==\s*NULL|!\s*\w+\s*\)|\(\s*!\s*\w+/.test(cl))return out('Checks whether something is missing (NULL), such as a file that could not be opened. If so, the lines inside deal with the problem.');
    return out('Checks a condition: '+cond(nc||cl)+'. The lines inside only run when it is true.');
  }
  if(/^for\b/.test(cl)){
    const f=/for\s*\(\s*(?:int\s+|size_t\s+)?(\w+)\s*=\s*([^;]+);\s*([^;]+);/.exec(cl);
    return out(f?'A loop: starts with '+f[1]+' = '+f[2].trim()+' and repeats while '+f[3].trim()+', moving on each time.':'A loop that repeats the lines inside.');
  }
  if(/^while\b/.test(cl)){
    if(/fgets|fscanf|getline/.test(nc))return out('Keeps looping while there is another line to read'+(/<\s*\w+/.test(cl)?' and there is still room to store it':'')+'.');
    return out('Keeps repeating the lines inside while: '+cond(nc||cl)+'.');
  }
  if(/^do\b/.test(cl))return out('Starts a loop that always runs at least once.');
  if(/^switch\b/.test(cl))return out('Picks one block of code to run depending on a value.');
  if(/^case\b/.test(cl))return out('One possible value for the choice above.');
  if(/^break\b/.test(cl))return out('Leaves the loop or choice right now.');
  if(/^continue\b/.test(cl))return out('Skips to the next round of the loop.');
  if((m=/^return\b\s*(.*);/.exec(cl))){
    const v=m[1].trim();
    if(fn&&fn.name==='main')return out('Ends the program'+(v==='0'?'. Returning 0 means it finished without errors.':v?', reporting '+v+' to the operating system.':'.'));
    return out(v?'Hands '+(v.length>40?'the result':v)+' back to the code that called '+(fn?fn.name+'()':'this function')+'.':'Leaves the function early.');
  }
  const calls=[...cl.matchAll(/\b([A-Za-z_]\w*)\s*\(/g)].map(x=>x[1]).filter(nm=>model.funcs.some(g=>g.name===nm)&&!(fn&&nm===fn.name&&n===fn.start));
  if(calls.length){const g=model.funcs.find(x=>x.name===calls[0]);return out('Runs '+g.name+'(). '+fnLead(g,model),g.name);}
  if(/\+\+|--/.test(cl)&&!/=/.test(cl))return out('Counts up (or down) by one.');
  if((m=/(\w+(?:\[[^\]]*\])*(?:->\w+|\.\w+)*)\s*\+=\s*(.+);/.exec(cl)))return out('Adds '+m[2].trim()+' to '+m[1]+'.');
  if(/=\s*'\\0'\s*;/.test(nc))return out('Puts the end-of-text marker in place, so the text is properly finished.');
  if((m=/^(?:const\s+)?(?:struct\s+)?[A-Za-z_]\w*[\s*]+(\w+)((?:\[[^\]]*\])*)\s*(?:=\s*(.+))?;$/.exec(cl))){
    const isChar=/^(?:const\s+)?char\b/.test(cl),dm=/\[([^\]]*)\]/.exec(m[2]||'');
    if(m[3]&&/^&/.test(m[3].trim()))return out('Creates '+m[1]+' as a shortcut that points at '+m[3].trim().slice(1)+', so the next lines can fill it in directly.');
    if(m[3])return out('Creates a variable called '+m[1]+' and starts it at '+m[3].trim()+'.');
    if(isChar&&dm)return out('Sets aside room for text called '+m[1]+' (up to '+dm[1]+' characters).');
    return out('Sets aside space for '+(m[2]?'a list called '+m[1]:'a variable called '+m[1])+'.');
  }
  if((m=/^([A-Za-z_][\w.\->\[\]()* +]*?)\s*=\s*([^=].*);$/.exec(cl)))return out('Stores '+(m[2].length>40?'a value':m[2].trim())+' in '+m[1].trim()+'.');
  if(cl==='{')return out('Opens a block of code.');
  if(cl==='}'||cl==='};')return out('Closes a block of code.');
  {let k=n-1;while(k>0&&!(p.cleanLines[k-1]||'').trim())k--;const prev=(p.cleanLines[k-1]||'').trim();
   if(prev&&/[,(&|+\-*\/=]$/.test(prev))return out('Continues the statement from the line above.');}
  return out('Part of '+(fn?fn.name+'()':'the program')+'.'+(fn?' '+fnLead(fn,model):''));
}

/* ---------- Graph: layouts, line routing, per-stage views ---------- */
const TOP=34;
function nodeH(n,compact,dense){
  const d=n.d;
  if(n.type==='file')return compact?44:44+(d.provided?16+d.preview.length*22+(d.total>d.preview.length?26:0):46);
  if(n.type==='struct')return compact?44:44+(Math.min(d.fields.length,8)+(d.fields.length>8?1:0))*24+12;
  if(n.type==='proc')return compact?56:dense?52:68;
  if(n.type==='io')return compact?44:70;
  return compact?44:52;
}
function layoutGraph(ns,raw,quiet){
  const cw=quiet?190:200,gp=quiet?70:100;
  const dense=ns.filter(n=>n.type==='proc').length>8,VG=quiet||dense?14:22;
  const nodes=ns.map(n=>({...n,compact:quiet}));
  nodes.forEach(n=>{n.h=nodeH(n,quiet,dense);});
  const used=[0,1,2,3].filter(c=>nodes.some(n=>n.col===c));
  let cols=used.map(c=>nodes.filter(n=>n.col===c));
  /* order each column to reduce crossing lines (barycenter sweeps) */
  const byId0={};nodes.forEach(n=>{byId0[n.id]=n;});
  const colIdx={},nbr={};
  const reidx=()=>cols.forEach((c,i)=>c.forEach(n=>{colIdx[n.id]=i;}));
  reidx();nodes.forEach(n=>{nbr[n.id]=[];});
  raw.filter(e=>byId0[e.from]&&byId0[e.to]&&byId0[e.from].col!==byId0[e.to].col).forEach(e=>{nbr[e.from].push(e.to);nbr[e.to].push(e.from);});
  const rank={};
  const setRank=()=>cols.forEach(c=>c.forEach((n,i)=>{rank[n.id]=c.length>1?i/(c.length-1):.5;}));
  setRank();
  const sweep=(ci,dir)=>{
    const bc=n=>{
      if(n.type==='more')return 2;
      const ids=nbr[n.id].filter(id=>dir<0?colIdx[id]<ci:colIdx[id]>ci);
      return ids.length?ids.reduce((a,id)=>a+rank[id],0)/ids.length:rank[n.id];
    };
    cols[ci]=cols[ci].map((n,i)=>({n,k:bc(n),i})).sort((a,b)=>a.k-b.k||a.i-b.i).map(x=>x.n);
    setRank();
  };
  for(let p=0;p<4;p++){
    for(let ci=1;ci<cols.length;ci++)sweep(ci,-1);
    for(let ci=cols.length-2;ci>=0;ci--)sweep(ci,1);
  }
  const colH=cols.map(c=>c.reduce((a,n)=>a+n.h,0)+VG*(c.length-1));
  const maxH=Math.max(0,...colH);
  cols.forEach((c,ci)=>{let y=TOP+(maxH-colH[ci])/2;c.forEach(n=>{n.x=ci*(cw+gp);n.y=y;n.w=cw;y+=n.h+VG;});});
  const hasCall=raw.some(e=>e.type==='call');
  const W=Math.max(1,used.length*cw+(used.length-1)*gp)+(hasCall?60:0),H=TOP+maxH+14;
  const byId={};nodes.forEach(n=>{byId[n.id]=n;});
  const es=raw.filter(e=>byId[e.from]&&byId[e.to]);
  const info=es.map(e=>{const a=byId[e.from],b=byId[e.to];let sa='r',sb='l';
    if(e.type==='call'){sb='r';}else if(a.x>b.x){sa='l';sb='r';}else if(a.x===b.x){sb='r';}
    return {e,a,b,sa,sb};});
  const groups={};
  info.forEach((it,i)=>{
    (groups[it.a.id+'@@'+it.sa]=groups[it.a.id+'@@'+it.sa]||[]).push({i,end:'ya',oy:it.b.y+it.b.h/2});
    (groups[it.b.id+'@@'+it.sb]=groups[it.b.id+'@@'+it.sb]||[]).push({i,end:'yb',oy:it.a.y+it.a.h/2});
  });
  Object.keys(groups).forEach(k=>{const arr=groups[k].sort((p,q)=>p.oy-q.oy);const nd=byId[k.split('@@')[0]];
    arr.forEach((g,j)=>{info[g.i][g.end]=nd.y+10+(nd.h-20)*((j+1)/(arr.length+1));});});
  const edges=info.map(it=>{
    const {a,b,sa,sb}=it;const x1=sa==='r'?a.x+a.w:a.x,x2=sb==='r'?b.x+b.w:b.x,y1=it.ya,y2=it.yb;let d,mx=(x1+x2)/2,my=(y1+y2)/2;
    if(it.e.type==='call'){const bu=34+Math.min(40,Math.abs(y2-y1)*.12);d=`M${x1} ${y1} C${x1+bu} ${y1} ${x2+bu} ${y2} ${x2} ${y2}`;mx=x1+bu*.75;}
    else if(x2>=x1){const dx=Math.max(34,(x2-x1)*.5);d=`M${x1} ${y1} C${x1+dx} ${y1} ${x2-dx} ${y2} ${x2} ${y2}`;}
    else{const dx=Math.max(34,(x1-x2)*.5);d=`M${x1} ${y1} C${x1-dx} ${y1} ${x2+dx} ${y2} ${x2} ${y2}`;}
    return {...it.e,d,mx,my,x1,y1,x2,y2};
  });
  const labels={0:'Inputs',1:'Structs',2:'Functions',3:'Outputs'};
  return {W,H,nodes,edges,quiet,colLabels:used.map((c,i)=>({x:i*(cw+gp),t:labels[c]})),empty:nodes.length===0};
}
function activeSet(raw,s){
  const nodes=new Set(),edges=new Set();
  if(s.kind==='blueprint'){s.structNames.forEach(n=>nodes.add('struct:'+n));return {nodes,edges};}
  raw.forEach(e=>{if(s.funcNames.includes(e.owner)){edges.add(e.id);nodes.add(e.from);nodes.add(e.to);}});
  s.funcNames.forEach(n=>nodes.add('fn:'+n));
  return {nodes,edges};
}
function buildGraph(model,stages){
  const {structs,funcs,fileNodes}=model;
  const stageNum={};stages.forEach(s=>s.funcNames.forEach(n=>{stageNum[n]=s.num;}));
  let procs=funcs.filter(f=>!f.asEdge),hiddenFn=0,shownS=structs,hiddenS=0;
  if(procs.length>10){
    const calledBy={};funcs.forEach(f=>f.calls.forEach(c=>{calledBy[c]=(calledBy[c]||0)+1;}));
    const rank=f=>(f.name==='main'?1e6:0)+(f.kind==='save'||f.kind==='score'?1e4:0)+(f.calls.length+(calledBy[f.name]||0))*50+f.structs.length*10+(f.end-f.start);
    const keep=new Set(procs.slice().sort((x,y)=>rank(y)-rank(x)).slice(0,9).map(f=>f.name));
    hiddenFn=procs.length-keep.size;procs=procs.filter(f=>keep.has(f.name));
  }
  if(structs.length>6){
    const uc=structs.map(s=>funcs.filter(f=>f.structs.includes(s)).length);
    const idx=structs.map((s,i)=>i).sort((x,y)=>uc[y]-uc[x]).slice(0,6);
    shownS=structs.filter((s,i)=>idx.includes(i));hiddenS=structs.length-6;
  }
  procs.sort((a,b)=>(a.name==='main')-(b.name==='main'));
  const nodes=[];
  const real=fileNodes.filter(x=>x.role!=='unused'),unused=fileNodes.length-real.length;
  real.forEach(x=>nodes.push({id:'file:'+x.key,type:'file',col:x.role==='out'?3:0,d:x}));
  shownS.forEach(s=>nodes.push({id:s.id,type:'struct',col:1,d:s}));
  procs.forEach(f=>{
    let sub='returns '+(f.ret.replace(/\b(static|inline|extern)\b/g,'').trim()||'void');
    const bits=[];if(f.stdinOps.length)bits.push('reads keyboard');if(f.args)bits.push('uses arguments');if(f.stdoutOps.length)bits.push('prints to console');
    if(f.name==='main')sub=f.calls.length?'runs the pipeline':(bits.join(' · ')||'program entry point');
    else if(f.kind==='save'&&f.writes.length)sub=(/a/.test(f.mode||'')?'appends to ':'writes to ')+f.writes[0];
    else if(f.kind==='load'&&f.reads.length)sub='reads '+f.reads[0];
    else if(f.calls.length)sub='calls '+f.calls.join(', ');
    if(f.name!=='main'&&sub==='returns void'&&bits.length)sub=bits.join(' · ');
    nodes.push({id:'fn:'+f.name,type:'proc',col:2,d:{f,sub,num:stageNum[f.name]||''}});
  });
  if(procs.some(f=>f.stdinOps.length))nodes.push({id:'io:stdin',type:'io',col:0,d:{title:'Keyboard input',sub:[...new Set(procs.flatMap(f=>f.stdinOps))].join(' · '),tag:'input',icon:'kbd'}});
  if(procs.some(f=>f.args))nodes.push({id:'io:args',type:'io',col:0,d:{title:'Command-line args',sub:'argc · argv',tag:'input',icon:'args'}});
  if(procs.some(f=>f.stdoutOps.length))nodes.push({id:'io:stdout',type:'io',col:3,d:{title:'Console output',sub:[...new Set(procs.flatMap(f=>f.stdoutOps))].join(' · '),tag:'output',icon:'console'}});
  const more=[];
  if(hiddenS)more.push({id:'struct:__more',type:'more',col:1,d:{label:'+'+hiddenS+' more structs',sub:'listed under Data Blueprints'}});
  if(hiddenFn)more.push({id:'fn:__more',type:'more',col:2,d:{label:'+'+hiddenFn+' more functions',sub:'see the code panel'}});
  const byId={};nodes.forEach(n=>{byId[n.id]=n;});
  const raw=[];
  const add=(from,to,owner,label,type)=>{if(!byId[from]||!byId[to])return;const id=from+'>'+to+':'+owner;if(!raw.some(e=>e.id===id))raw.push({id,from,to,owner,label,type});};
  funcs.forEach(f=>{
    const rk=[...new Set(f.reads.map(baseName))],wk=[...new Set(f.writes.map(baseName))];
    if(f.stdinOps.length)add('io:stdin','fn:'+f.name,f.name,f.stdinOps[0],'read');
    if(f.args)add('io:args','fn:'+f.name,f.name,'','read');
    if(f.stdoutOps.length)add('fn:'+f.name,'io:stdout',f.name,f.stdoutOps[0],'write');
    if(f.asEdge)rk.forEach(k=>f.loadStructs.forEach(s=>add('file:'+k,s.id,f.name,f.name,'fill')));
    else rk.forEach(k=>add('file:'+k,'fn:'+f.name,f.name,'','read'));
    wk.forEach(k=>add('fn:'+f.name,'file:'+k,f.name,f.ops.find(o=>/fprintf|fputs|fwrite/.test(o))||'writes','write'));
    if(f.name!=='main'&&!f.asEdge&&f.kind!=='load')f.structs.forEach(s=>add(s.id,'fn:'+f.name,f.name,'','use'));
    if(f.name!=='main')f.calls.forEach(c=>{const g=funcs.find(x=>x.name===c);if(g&&g.name!=='main'&&!g.asEdge)add('fn:'+f.name,'fn:'+c,f.name,'','call');});
  });
  /* the "everything" view */
  let ns=nodes.slice();
  const files=ns.filter(n=>n.type==='file');
  if(files.length>8){const drop=new Set(files.slice(8).map(n=>n.id));ns=ns.filter(n=>!drop.has(n.id));ns.push({id:'file:__more',type:'more',col:0,d:{label:'+'+drop.size+' more files',sub:'not drawn'}});}
  if(unused)ns.push({id:'file:__unused',type:'more',col:0,d:{label:'+'+unused+' unused file'+(unused===1?'':'s'),sub:'not read or written by the code'}});
  more.forEach(m=>ns.push(m));
  const all=layoutGraph(ns,raw.filter(e=>e.type!=='use'),true);
  const byStage={},active={};
  stages.forEach(s=>{
    const a=activeSet(raw,s);active[s.id]=a;
    byStage[s.id]=s.kind==='main'?all:layoutGraph(nodes.filter(n=>a.nodes.has(n.id)),raw.filter(e=>a.edges.has(e.id)),false);
  });
  return {byStage,all,active};
}

/* ---------- UI ---------- */
const ICONS={
  doc:'M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z M14 3v5h5 M9 13h6 M9 17h4',
  table:'M3 5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z M3 10h18 M9 10v11',
  flow:'M4 6h6v5H4z M14 13h6v5h-6z M10 8.5h2a2 2 0 0 1 2 2V13',
  chevL:'m15 18-6-6 6-6',chevR:'m9 18 6-6-6-6',chevD:'m6 9 6 6 6-6',chevU:'m18 15-6-6-6 6',
  sun:'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8z M12 2v2 M12 20v2 M4.9 4.9l1.4 1.4 M17.7 17.7l1.4 1.4 M2 12h2 M20 12h2 M4.9 19.1l1.4-1.4 M17.7 6.3l1.4-1.4',
  moon:'M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z',
  folder:'M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z',
  x:'M18 6 6 18 M6 6l12 12',upload:'M12 16V4 M7 9l5-5 5 5 M4 20h16',plus:'M12 5v14 M5 12h14',
  trash:'M4 7h16 M10 11v6 M14 11v6 M6 7l1 12a2 2 0 0 0 2 2h6a2 2 0 0 0 2-2l1-12 M9 7V4h6v3',
  pencil:'M4 20h4L19 9l-4-4L4 16z M13.5 6.5l4 4',code:'m8 8-4 4 4 4 M16 8l4 4-4 4 M14 5l-4 14',
  kbd:'M4 7a1 1 0 0 1 1-1h14a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1z M8 10h.01 M12 10h.01 M16 10h.01 M8 14h8',
  console:'M4 5a1 1 0 0 1 1-1h14a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1z M8 10l3 2-3 2 M13 15h4',
  ret:'M9 14 4 9l5-5 M4 9h10a6 6 0 0 1 6 6v3',
  args:'M5 12h14 M13 6l6 6-6 6'
};
const Icon=({name,size=16,sw=1.8})=>h('svg',{width:size,height:size,viewBox:'0 0 24 24',fill:'none',stroke:'currentColor',strokeWidth:sw,strokeLinecap:'round',strokeLinejoin:'round','aria-hidden':true},h('path',{d:ICONS[name]}));

const KW=new Set('if else for while do switch case break continue return goto sizeof typedef struct union enum static extern const volatile register inline default'.split(' '));
const TY=new Set('int char void float double long short unsigned signed FILE size_t time_t bool uint8_t uint16_t uint32_t uint64_t int8_t int16_t int32_t int64_t'.split(' '));
function highlight(line,user){
  if(/^\s*(\*|\/\*)/.test(line))return [h('span',{key:0,className:'k-com'},line)];
  const out=[],re=/(\/\*.*?\*\/|\/\*.*$|\/\/.*$)|("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|(^\s*#\s*\w+)|(\b\d[\w.]*\b)|([A-Za-z_]\w*)(?=\s*\()|([A-Za-z_]\w*)/g;
  let last=0,m,k=0;
  while((m=re.exec(line))){
    if(m.index>last)out.push(line.slice(last,m.index));
    let c=null;
    if(m[1])c='k-com';else if(m[2])c='k-str';else if(m[3])c='k-pre';else if(m[4])c='k-num';
    else if(m[5])c=KW.has(m[5])?'k-kw':TY.has(m[5])?'k-ty':'k-fn';
    else if(m[6])c=KW.has(m[6])?'k-kw':(TY.has(m[6])||user.includes(m[6]))?'k-ty':null;
    out.push(c?h('span',{key:k++,className:c},m[0]):m[0]);last=m.index+m[0].length;
  }
  if(last<line.length)out.push(line.slice(last));
  return out;
}

function Editable({value,onCommit}){
  const init=useRef(value);
  return h('p',{className:'editable',contentEditable:true,suppressContentEditableWarning:true,spellCheck:false,
    onBlur:e=>onCommit(e.currentTarget.innerText.trim()),
    onKeyDown:e=>{if(e.key==='Escape')e.currentTarget.blur();}},init.current);
}
function IoStrip({io}){
  const icon={kbd:'kbd',args:'args',file:'doc',console:'console',ret:'ret',param:'args'};
  const label=c=>c.t==='param'?'Passed in':c.t==='ret'?(c.n==='Exit code'?'Exit code':'Returns'):c.t==='console'?'Screen':c.t==='kbd'?'Keyboard':c.t==='args'?'Launch options':c.n;
  const sub=c=>c.t==='param'||c.t==='ret'?String(c.d||''):c.t==='console'?(String(c.d||'').match(/"[^"]*"/g)||[]).slice(0,1).join(''):'';
  const row=(t,items)=>h('div',{className:'ior'},h('span',{className:'iol'},t),
    h('div',{className:'ioc'},items.length?items.slice(0,5).map((c,i)=>h('span',{key:i,className:'iochip',title:c.d||''},h(Icon,{name:icon[c.t]||'doc',size:13}),label(c),sub(c)?h('em',null,sub(c)):null)).concat(items.length>5?[h('span',{key:'m',className:'iomore'},'+'+(items.length-5)+' more')]:[]):h('span',{className:'ionone'},'Nothing')));
  return h('div',{className:'iostrip'},row('Takes in',io.inputs),row('Gives out',io.outputs));
}
function SummaryCard({stage,edit,ver,onEdit,onReset}){
  const what=(edit&&edit.what)||stage.what,why=(edit&&edit.why)||stage.why;
  const chips=stage.chips.slice(0,7),extra=stage.chips.length-chips.length;
  return h('div',{className:'card sum'},
    h('div',{className:'sum-top'},
      h('span',{className:'eyebrow'},'Stage '+stage.num+' · '+stage.pill),
      edit&&(edit.what||edit.why)?h('button',{className:'reset',onClick:onReset},'Reset text'):h('span',{className:'hint'},h(Icon,{name:'pencil',size:13}),'Click text to edit')),
    h('h1',null,stage.title),
    stage.io&&h(IoStrip,{io:stage.io}),
    h('div',{className:'lbl'},"What's going on"),
    h(Editable,{key:stage.id+'w'+ver,value:what,onCommit:t=>onEdit('what',t,stage.what)}),
    h('div',{className:'lbl'},"Why it's done this way"),
    h(Editable,{key:stage.id+'y'+ver,value:why,onCommit:t=>onEdit('why',t,stage.why)}));
}
function CodeCard({stage,model,ln,setLn,sel,jumpTo}){
  const [full,setFull]=useState(false);
  const sn=stage.snippet,rows=full?sn.full:sn.compact;
  const canExpand=sn.full.filter(r=>r.type==='code').length>sn.compact.filter(r=>r.type==='code').length;
  const selFn=sel&&sel.indexOf('fn:')===0?model.funcs.find(f=>'fn:'+f.name===sel):null;
  const ex=ln?explainLine(model,ln.file,ln.n):null;
  const pick=r=>setLn(ln&&ln.file===r.file&&ln.n===r.n?null:{file:r.file,n:r.n});
  return h('div',{className:'card code'},
    h('div',{className:'code-h'},
      h('span',{className:'fpill'},h(Icon,{name:'code',size:14}),sn.fileLabel),
      sn.range&&h('span',{className:'range'},sn.range),
      rows.some(r=>r.key)&&h('span',{className:'legend'},h('i'),'input / output lines'),h('span',{className:'grow'}),
      h('span',{className:'tip'},'Click any line to understand it'),
      canExpand&&h('button',{className:'ghost',onClick:()=>setFull(!full)},full?'Show essentials':'View full context',h(Icon,{name:full?'chevU':'chevD',size:14}))),
    h('div',{className:'code-b'+(full?' scroll':'')},rows.map((r,i)=>{
      if(r.type==='sep')return h('div',{key:i,className:'sp'});
      if(r.type==='gap')return h('div',{key:i,className:'cl gapl'},h('span',{className:'ln'}),h('span',{className:'lt'},'⋯'));
      const on=ln&&ln.file===r.file&&ln.n===r.n,rel=selFn&&r.file===selFn.file&&r.n>=selFn.start&&r.n<=selFn.end;
      return h('div',{key:i,role:'button',tabIndex:0,onClick:()=>pick(r),onKeyDown:e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(r);}},
        className:'cl click'+(full&&!r.essential?' dim':'')+(r.key?' key':'')+(rel?' rel':'')+(on?' sel':'')},
        h('span',{className:'ln'},r.n),h('span',{className:'lt'},highlight(r.text,stage.userTypes)));
    })),
    ex&&h('div',{className:'explain'},
      h('div',{className:'ex-h'},h('b',null,'Line '+ln.n),ex.fn&&h('span',null,'in '+ex.fn+'()'),h('span',{className:'grow'}),
        h('button',{className:'ibtn sm','aria-label':'Close explanation',onClick:()=>setLn(null)},h(Icon,{name:'x',size:14}))),
      h('div',{className:'ex-code'},ex.text),
      h('p',null,ex.say),
      ex.jump&&h('button',{className:'ghost',onClick:()=>jumpTo('fn:'+ex.jump)},'Show '+ex.jump+'() in the diagram',h(Icon,{name:'chevR',size:14}))));
}

function Detail({det,onClose,onPick,names}){
  const ref=useRef(null);
  useEffect(()=>{try{ref.current&&ref.current.scrollIntoView({block:'nearest',behavior:'smooth'});}catch(e){}},[det.id]);
  const box=det.box;
  return h('div',{className:'card detail',ref},
    h('div',{className:'dh2'},h(Icon,{name:det.icon,size:18}),h('b',null,det.title),h('span',{className:'dtag'},det.tag),h('span',{className:'grow'}),
      h('button',{className:'ibtn sm','aria-label':'Close details',onClick:onClose},h(Icon,{name:'x',size:15}))),
    h('p',{className:'dlead'},det.lead),
    h('div',{className:'dgrid'+(box?'':' one')},
      h('div',{className:'dfacts'},det.facts.map((f,i)=>h('div',{key:i,className:'dfact'},h('span',{className:'dk'},f.k),
        h('span',{className:'dv'},f.items?f.items.map((it,j)=>h('button',{key:j,className:'dchip',onClick:()=>onPick(it.id)},it.label)):f.v)))),
      box&&h('div',{className:'dbox'},h('div',{className:'lbl'},box.title),
        box.kind==='code'?h('div',{className:'dcode'},box.lines.map(l=>h('div',{key:l.n,className:'cl'},h('span',{className:'ln'},l.n),h('span',{className:'lt'},highlight(l.text,names))))):
        box.kind==='rows'?h('div',{className:'drows'},box.rows.map((r,i)=>h('div',{key:i,className:'prow'},r))):
        h('div',{className:'dfields'},box.fields.map((f,i)=>h('div',{key:i,className:'dfield'},h('span',{className:'t'},f.type),h('span',{className:'n'},f.name),h('span',{className:'s'},f.say+(f.bytes!=null?' · '+f.bytes+' B':''))))))));
}

function Canvas({graph,stage,model,mode,setMode,sel,select,clearSel}){
  const ref=useRef(null);const [sz,setSz]=useState({w:900});const [hov,setHov]=useState(null);
  useLayoutEffect(()=>{
    const el=ref.current;if(!el)return;
    const upd=()=>{const r=el.getBoundingClientRect();setSz(s=>Math.abs(s.w-r.width)<1?s:{w:r.width});};
    upd();const ro=new ResizeObserver(upd);ro.observe(el);return()=>ro.disconnect();
  },[]);
  const isMain=stage.kind==='main',showAll=isMain||mode==='all';
  const g=(graph&&(showAll?graph.all:graph.byStage[stage.id]))||{W:1,H:1,nodes:[],edges:[],colLabels:[],empty:true};
  const act=(!isMain&&mode==='all'&&graph)?graph.active[stage.id]:null;
  const q=!!g.quiet;
  const sc=Math.max(.5,Math.min((sz.w-48)/g.W,1.25));
  const hi=hov||sel;
  const conn=useMemo(()=>{
    if(!hi)return null;const es=new Set(),ns=new Set([hi]);const ow=hi.indexOf('fn:')===0?hi.slice(3):null;
    g.edges.forEach(e=>{if(e.from===hi||e.to===hi||(ow&&e.owner===ow)){es.add(e.id);ns.add(e.from);ns.add(e.to);}});
    return {es,ns};
  },[hi,g]);
  const det=sel?detailFor(sel,model):null;
  const names=model.structs.map(s=>s.name);
  const nodeCls=n=>{
    let c='node';
    if(act?act.nodes.has(n.id):!q)c+=' on';
    if(act&&!act.nodes.has(n.id))c+=' dim';
    if(conn&&!conn.ns.has(n.id))c+=' fade';
    if(sel===n.id)c+=' sel';
    if(n.type==='more')c+=' nomore';
    return c;
  };
  const evt=n=>n.type==='more'?{}:{onMouseEnter:()=>setHov(n.id),onMouseLeave:()=>setHov(null),onClick:e=>{e.stopPropagation();select(n.id);}};
  return h('div',{className:'cv'},
    h('div',{className:'panel',ref,style:{height:Math.max(260,Math.round(g.H*sc)+120)},onClick:clearSel},
      h('div',{className:'badge'},h('b',null,stage.num),showAll&&!isMain?'Everything, this step lit':q?'Everything at a glance':stage.title),
      !isMain&&h('div',{className:'seg',role:'group','aria-label':'Diagram view',onClick:e=>e.stopPropagation()},
        h('button',{className:mode==='focus'?'on':'',onClick:()=>setMode('focus')},'This step'),
        h('button',{className:mode==='all'?'on':'',onClick:()=>setMode('all')},'Everything')),
      h('div',{className:'legend2'},
        h('span',null,h('i',{className:'lg read'}),'reads / fills'),h('span',null,h('i',{className:'lg write'}),'writes'),h('span',null,h('i',{className:'lg call'}),'calls'),
        h('span',{className:'hintc'},'Click any box for details')),
      g.empty?h('div',{className:'empty'},'Nothing to draw for this stage.'):
      h('div',{className:'panel-in'},h('div',{style:{width:g.W*sc,height:g.H*sc}},
        h('div',{className:'world',style:{width:g.W,height:g.H,transform:'scale('+sc+')'}},
          h('svg',{className:'edges',width:g.W,height:g.H},
            h('defs',null,['read','write','call','use'].map(k=>h('marker',{key:k,id:'ar-'+k,viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:9,markerHeight:9,markerUnits:'userSpaceOnUse',orient:'auto'},h('path',{className:'mk mk-'+k,d:'M1 1.5 L9 5 L1 8.5z'})))),
            g.edges.map(e=>{
              const kind=e.type==='fill'?'read':e.type;
              const on=act?act.edges.has(e.id):!q,hot=!!(conn&&conn.es.has(e.id)),dimE=act&&!act.edges.has(e.id),fade=conn&&!hot;
              const lb=(on||hot)&&e.label&&(hot||!q)?(e.label.length>12?e.label.slice(0,11)+'…':e.label):'';const lw=lb?lb.length*6.6+14:0;
              return h('g',{key:e.id,className:'edge k-'+kind+(on?' on':'')+(hot?' hot':'')+(dimE?' dim':'')+(fade?' fade':'')},
                h('path',{className:'halo',d:e.d}),
                h('path',{className:'base',d:e.d,markerEnd:'url(#ar-'+kind+')'}),
                (on||hot)&&h('path',{className:'flow',d:e.d}),
                h('circle',{className:'port',cx:e.x1,cy:e.y1,r:3.6}),h('circle',{className:'port',cx:e.x2,cy:e.y2,r:3.6}),
                lb&&(kind==='read'||kind==='write')&&h('g',{className:'elab',onMouseEnter:()=>setHov('fn:'+e.owner),onMouseLeave:()=>setHov(null),onClick:ev=>{ev.stopPropagation();select('fn:'+e.owner);}},h('rect',{x:e.mx-lw/2,y:e.my-10,width:lw,height:20,rx:10}),h('text',{x:e.mx,y:e.my+3.8,textAnchor:'middle'},lb)));
            })),
          g.colLabels.map(c=>h('div',{key:c.t,className:'colh',style:{left:c.x+4}},c.t)),
          g.nodes.map(n=>{
            const st={left:n.x,top:n.y,width:n.w,height:n.h},d=n.d,cn=nodeCls(n),ev=evt(n);
            if(n.type==='file')return h('div',{key:n.id,className:cn+(d.provided?'':' missing'),style:st,...ev},
              h('div',{className:'nh'+(n.compact?' solo':'')},h(Icon,{name:'doc',size:16}),h('span',{className:'nname'},d.name),h('span',{className:'ntag'},{in:'input',out:'output',inout:'in / out',unused:'unused'}[d.role])),
              n.compact?null:d.provided?h('div',{className:'pv'},d.preview.map((l,i)=>h('div',{key:i,className:'prow'+(d.header&&i===0?' hd':'')},l))):h('div',{className:'pv prow hd'},'Not provided'),
              !n.compact&&d.provided&&d.total>d.preview.length?h('div',{className:'more'},'+'+(d.total-d.preview.length)+' more lines'):null);
            if(n.type==='io')return h('div',{key:n.id,className:cn,style:st,...ev},
              h('div',{className:'nh'+(n.compact?' solo':'')},h(Icon,{name:d.icon,size:16}),h('span',{className:'nname'},d.title),h('span',{className:'ntag'},d.tag)),
              n.compact?null:h('div',{className:'pv tight'},h('div',{className:'prow'},d.sub||'')));
            if(n.type==='struct')return h('div',{key:n.id,className:cn,style:st,...ev},
              h('div',{className:'nh'+(n.compact?' solo':'')},h(Icon,{name:'table',size:16}),h('span',{className:'nname'},d.name),h('span',{className:'ntag'},d.size!=null?d.size+' B':'')),
              n.compact?null:h('div',{style:{paddingTop:6}},d.fields.slice(0,8).map((f,i)=>h('div',{key:i,className:'srow'},h('span',{className:'t'},f.name?f.type:''),h('span',{className:'n'},f.name?f.name+f.dims:f.type),h('span',{className:'b'},f.bytes!=null?f.bytes+' B':''))),d.fields.length>8&&h('div',{className:'srow'},h('span',{className:'n',style:{color:'var(--muted)'}},'+'+(d.fields.length-8)+' more fields'))));
            if(n.type==='more')return h('div',{key:n.id,className:cn+' proc',style:{...st,borderStyle:'dashed'}},
              h('div',{className:'l1'},h(Icon,{name:'flow',size:16}),h('span',{className:'nname'},d.label)),n.compact?null:h('div',{className:'sub'},d.sub));
            return h('div',{key:n.id,className:cn+' proc',style:st,...ev},
              h('div',{className:'l1'},h(Icon,{name:'flow',size:16}),h('span',{className:'nname'},d.f.name+'()'),d.num&&h('span',{className:'nn'},d.num)),
              h('div',{className:'sub'},d.sub));
          }))))),
    det&&h(Detail,{det,onClose:clearSel,onPick:select,names}));
}

function Header({project,stages,idx,go,theme,toggleTheme,openDrawer}){
  const nav=useRef(null);
  useEffect(()=>{try{const el=nav.current&&nav.current.querySelector('.pill.on');if(el&&nav.current.scrollWidth>nav.current.clientWidth)nav.current.scrollTo({left:el.offsetLeft-nav.current.clientWidth/2+el.offsetWidth/2,behavior:'smooth'});}catch(e){}},[idx]);
  return h('header',{className:'top'},h('div',{className:'top-in'},
    h('div',{className:'brand'},h('span',{className:'logo'},h(Icon,{name:'flow',size:15,sw:2})),h('span',{className:'brand-name'},'C-Flow'),h('span',{className:'brand-sep'}),h('span',{className:'proj'},project)),
    h('nav',{className:'pills',ref:nav,'aria-label':'Presentation stages'},stages.map((s,i)=>h('button',{key:s.id,className:'pill'+(i===idx?' on':'')+(i<idx?' done':''),onClick:()=>go(i),'aria-current':i===idx?'step':undefined},h('span',{className:'pn'},s.num),s.pill))),
    h('div',{className:'tools'},
      h('button',{className:'ibtn','aria-label':'Previous stage',title:'Previous (←)',disabled:idx<=0,onClick:()=>go(idx-1)},h(Icon,{name:'chevL'})),
      h('button',{className:'ibtn','aria-label':'Next stage',title:'Next (→)',disabled:idx>=stages.length-1,onClick:()=>go(idx+1)},h(Icon,{name:'chevR'})),
      h('button',{className:'ibtn','aria-label':'Toggle dark mode',title:'Light / dark',onClick:toggleTheme},h(Icon,{name:theme==='dark'?'sun':'moon'})))));
}


const INIT=(()=>{try{const d=JSON.parse(document.getElementById('cflow-data').textContent);return {files:d.files||[],project:d.project||'C project'};}catch(e){return {files:[],project:'C project'};}})();

function App(){
  const [files]=useState(()=>INIT.files.map(f=>({id:uid(),name:f.name,content:f.content})));
  const project=INIT.project;
  const [idx,setIdx]=useState(0);
  const [edits,setEdits]=useState({});
  const [ver,setVer]=useState(0);
  const [sel,setSel]=useState(null);
  const [mode,setMode]=useState('focus');
  const [ln,setLn]=useState(null);
  const [theme,setTheme]=useState(()=>{let t=null;try{t=localStorage.getItem('cflow-theme');}catch(e){}return t||'light';});
  useEffect(()=>{document.documentElement.setAttribute('data-theme',theme);try{localStorage.setItem('cflow-theme',theme);}catch(e){}},[theme]);
  const model=useMemo(()=>{try{return analyze(files);}catch(e){return {structs:[],funcs:[],fileNodes:[],defs:{},defLines:{},codeByName:{},hasCode:false};}},[files]);
  const stages=useMemo(()=>{try{return buildStages(model,project);}catch(e){return [];}},[model]);
  const graph=useMemo(()=>{try{return buildGraph(model,stages);}catch(e){return {byStage:{},all:null,active:{}};}},[model,stages]);
  const cur=Math.min(idx,Math.max(0,stages.length-1));
  const go=i=>setIdx(Math.max(0,Math.min(stages.length-1,i)));
  useEffect(()=>{try{window.scrollTo(0,0);}catch(e){}setSel(null);setLn(null);},[cur]);
  useEffect(()=>{
    const onKey=e=>{
      const t=e.target;
      if(t&&(t.isContentEditable||/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)||(t.closest&&t.closest('[role=slider],[role=tab],[role=listbox],[data-baseweb=select]'))))return;
      if(e.metaKey||e.ctrlKey||e.altKey)return;
      if(e.key==='Escape'){setSel(null);setLn(null);return;}
      if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();setIdx(i=>Math.min(stages.length-1,i+1));}
      else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();setIdx(i=>Math.max(0,i-1));}
      else if(e.key==='Home')setIdx(0);else if(e.key==='End')setIdx(stages.length-1);
    };
    window.addEventListener('keydown',onKey);
    let pd=null;
    try{pd=window.parent&&window.parent!==window?window.parent.document:null;if(pd){if(pd.__cflowKey)pd.removeEventListener('keydown',pd.__cflowKey);pd.__cflowKey=onKey;pd.addEventListener('keydown',onKey);}}catch(e){pd=null;}
    try{window.focus();}catch(e){}
    return()=>{window.removeEventListener('keydown',onKey);try{if(pd&&pd.__cflowKey===onKey){pd.removeEventListener('keydown',onKey);pd.__cflowKey=null;}}catch(e){}};
  },[stages.length]);
  const stage=stages[cur];
  const select=id=>{const g=stage&&graph.byStage[stage.id];if(g&&stage.kind!=='main'&&!g.nodes.some(n=>n.id===id)&&!(id.indexOf('fn:')===0&&g.edges.some(e=>e.owner===id.slice(3))))setMode('all');setSel(id);};
  const clearSel=()=>setSel(null);
  const onEdit=(field,text,def)=>setEdits(o=>{const e={...(o[stage.id]||{})};if(!text||text===def)delete e[field];else e[field]=text;return {...o,[stage.id]:e};});
  const onReset=()=>{setEdits(o=>{const n={...o};delete n[stage.id];return n;});setVer(v=>v+1);};
  return h('div',{className:'app'},
    h(Header,{project,stages,idx:cur,go,theme,toggleTheme:()=>setTheme(t=>t==='dark'?'light':'dark')}),
    stage?h('main',{className:'stage'},
      h('section',{className:'left',key:stage.id+ver},h(SummaryCard,{stage,edit:edits[stage.id],ver,onEdit,onReset})),
      h('section',{className:'right',key:'d'+stage.id},h(Canvas,{graph,stage,model,mode,setMode,sel,select,clearSel})),
      h('section',{className:'left',key:'c'+stage.id},h(CodeCard,{stage,model,ln,setLn,sel,jumpTo:select}))):
    h('main',{className:'stage'},h('div',{className:'card empty'},h('h2',{style:{color:'var(--fg)',margin:'0 0 8px'}},'Nothing to present yet'),h('p',{style:{margin:0}},'The code has no structs, functions or file operations to map. Add a .c file in the sidebar under Manage Project Files.'))));
}
if(typeof window!=='undefined')window.__cflow={analyze,buildStages,buildGraph};
ReactDOM.createRoot(document.getElementById('root')).render(h(App));

})();</script></body></html>
'''


main()
