import streamlit as st

def load_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    :root { --bg:#101a16; --panel:#192720; --panel2:#20332a; --green:#28794a; --mint:#8ee0ad; --gold:#d6b56d; --muted:#91a296; }
    html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
    .stApp { background:var(--bg); color:#e8eee9; }
    [data-testid="stHeader"] { background:transparent; }
    [data-testid="stSidebar"] { background:#17251e; border-right:1px solid #29392f; }
    [data-testid="stSidebar"] > div:first-child { padding-top:1.4rem; }
    [data-testid="stSidebar"] [data-testid="stRadio"] label { color:#c5d2c9; }
    [data-testid="stSidebar"] [data-testid="stRadio"] label p { font-size:0.93rem; }
    .brand { display:flex; align-items:center; gap:12px; padding:0.3rem 0 2rem; color:#f1f6f2; }
    .brand-icon { color:#79d6a0; font-size:2rem; }
    .brand b { display:block; font-family:Manrope,sans-serif; letter-spacing:2px; font-size:1rem; }
    .brand small { color:#82978a; font-size:.58rem; letter-spacing:1.6px; }
    .side-caption,.eyebrow { color:#8da193; font-size:.65rem; letter-spacing:1.8px; font-weight:700; }
    .connection { color:#b7c8bc; font-size:.75rem; padding:.5rem 0; }
    .dot { display:inline-block; width:7px; height:7px; border-radius:50%; background:#63cb8a; margin-right:8px; }
    h1,h2,h3 { font-family:Manrope,sans-serif !important; color:#f0f5f1; }
    h1 { font-size:2rem !important; margin:.25rem 0 !important; }
    .subhead { color:#9eafa3; margin-top:0; font-size:.92rem; }
    .hero { background:linear-gradient(110deg,#244632,#182b20); border:1px solid #345640; border-radius:16px; padding:2rem; display:flex; justify-content:space-between; align-items:center; margin:1.4rem 0; min-height:220px; }
    .hero h2 { font-size:2rem; line-height:1.25; margin:.65rem 0; }
    .hero p { color:#c0d0c4; max-width:520px; }
    .gold-label { color:#d9bb78; font-size:.65rem; letter-spacing:2px; font-weight:700; }
    .hero-mark { color:#b3d7a8; opacity:.16; font-size:8rem; padding-right:1rem; }
    .metric-card,.feature-card { background:#192720; border:1px solid #2a3b30; border-radius:12px; padding:1.15rem; min-height:125px; margin-bottom:.8rem; }
    .metric-label { color:#aab9af; font-size:.68rem; letter-spacing:1px; }
    .metric-value { color:#f2f6f3; font:800 2rem Manrope,sans-serif; margin:.35rem 0; }
    .metric-note { color:#87998d; font-size:.72rem; }
    .section-title { font:700 1rem Manrope,sans-serif; margin:1.5rem 0 .8rem; color:#edf4ef; }
    .feature-card { min-height:0; margin-bottom:.7rem; }
    .feature-card p { color:#9eafa3; font-size:.82rem; margin:.4rem 0 0; }
    .stButton button, .stFormSubmitButton button { background:#28794a; color:white; border:1px solid #3b8a5a; border-radius:8px; font-weight:600; }
    .stButton button:hover, .stFormSubmitButton button:hover { background:#34965d; color:white; border-color:#65b981; }
    input, textarea { color-scheme:dark; }
    [data-baseweb="input"],[data-baseweb="textarea"],[data-baseweb="select"] { background:#111c16; }
    [data-testid="stDataFrame"] { border:1px solid #304337; border-radius:9px; overflow:hidden; }
    [data-baseweb="tab-list"] { gap:.4rem; }
    [data-baseweb="tab"] { color:#b9c8be; }
    [aria-selected="true"][data-baseweb="tab"] { color:#8ee0ad !important; }
    .stAlert { border-radius:9px; }
    .footer { color:#718579; text-align:center; font-size:.62rem; letter-spacing:1.5px; padding:2.5rem 0 1rem; }
    @media(max-width:700px) { .hero { padding:1.25rem; } .hero h2 { font-size:1.5rem; } .hero-mark { font-size:4rem; } h1 { font-size:1.6rem !important; } }
    </style>
    """, unsafe_allow_html=True)
