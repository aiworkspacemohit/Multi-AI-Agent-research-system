import streamlit as st
from datetime import datetime
from pipeline import run_research_pipeline

# ---------------------------
# Page Configuration
# ---------------------------
st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon=":brain:",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------
# Custom CSS
# ---------------------------
st.markdown("""
<style>

/* ---------- Global ---------- */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    font-size: 18px;
}

.main {
    padding-top: 1.5rem;
}

p, li, span, label, div {
    font-size: 1.05rem;
}

#MainMenu, footer, header {visibility: hidden;}

/* ---------- Header ---------- */
.hero {
    background: linear-gradient(135deg, #1E3A5F 0%, #2D5F8A 55%, #3A7CA5 100%);
    padding: 3rem 2.75rem;
    border-radius: 18px;
    margin-bottom: 2rem;
    box-shadow: 0 8px 24px rgba(30,58,95,0.18);
}

.hero-title {
    font-size: 2.9rem;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 0.5rem;
    letter-spacing: -0.5px;
}

.hero-subtitle {
    font-size: 1.3rem;
    color: rgba(255,255,255,0.88);
    font-weight: 400;
    line-height: 1.5;
}

.pipeline-flow {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-top: 1.5rem;
    flex-wrap: wrap;
}

.flow-step {
    background: rgba(255,255,255,0.14);
    border: 1px solid rgba(255,255,255,0.28);
    color: #fff;
    padding: 9px 20px;
    border-radius: 24px;
    font-size: 1.02rem;
    font-weight: 600;
    letter-spacing: 0.02em;
}

.flow-arrow {
    color: rgba(255,255,255,0.65);
    font-size: 1.2rem;
}

/* ---------- Cards ---------- */
.card {
    background: #ffffff;
    border: 1px solid #e6e9ee;
    border-radius: 14px;
    padding: 1.75rem 2rem;
    box-shadow: 0 1px 3px rgba(16,24,40,0.05);
    margin-bottom: 1.25rem;
}

.section-label {
    font-size: 0.95rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #6b7684;
    margin-bottom: 0.5rem;
}

.report-box {
    background: #fbfcfd;
    padding: 2rem;
    border-radius: 12px;
    border: 1px solid #e6e9ee;
    line-height: 1.75;
    font-size: 1.15rem;
    color: #1f2937;
}

.feedback-box {
    background: #fff9ec;
    border: 1px solid #f3e0ab;
    border-left: 5px solid #d9a441;
    padding: 1.5rem 1.75rem;
    border-radius: 10px;
    color: #4a3b12;
    font-size: 1.1rem;
    line-height: 1.65;
}

.status-pill {
    display: inline-block;
    padding: 7px 18px;
    border-radius: 24px;
    font-size: 1rem;
    font-weight: 700;
    background: #e6f6ec;
    color: #1c7c4d;
}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #14213a 0%, #0d1729 100%);
    padding-top: 0.5rem;
}

[data-testid="stSidebar"] * {
    color: #e5e9f2 !important;
    font-size: 1.05rem;
}

.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 1.25rem 0.25rem 1.1rem 0.25rem;
}

.sidebar-brand-icon {
    width: 42px;
    height: 42px;
    border-radius: 10px;
    background: linear-gradient(135deg, #3A7CA5, #2D5F8A);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3rem;
    font-weight: 800;
    color: #fff;
    flex-shrink: 0;
}

.sidebar-brand-text {
    font-size: 1.25rem;
    font-weight: 700;
    line-height: 1.2;
}

.sidebar-brand-sub {
    font-size: 0.85rem !important;
    color: #8ea0bd !important;
    font-weight: 400;
}

.sidebar-panel {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 14px;
    padding: 1.25rem 1.25rem;
    margin-bottom: 1.1rem;
}

.sidebar-panel-title {
    font-size: 0.82rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: #8ea0bd !important;
    margin-bottom: 0.9rem !important;
}

.sidebar-step {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    margin-bottom: 0.9rem;
}

.sidebar-step:last-child {
    margin-bottom: 0;
}

.sidebar-step-num {
    width: 26px;
    height: 26px;
    min-width: 26px;
    border-radius: 50%;
    background: rgba(58,124,165,0.35);
    border: 1px solid rgba(58,124,165,0.6);
    color: #cfe0ef !important;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.85rem !important;
    font-weight: 700 !important;
}

.sidebar-step-body { line-height: 1.35; }

.sidebar-step-name {
    font-weight: 700 !important;
    font-size: 0.98rem !important;
    color: #fff !important;
}

.sidebar-step-desc {
    font-size: 0.87rem !important;
    color: #9fb0c9 !important;
}

.sidebar-tag {
    display: inline-block;
    background: rgba(58,124,165,0.25);
    border: 1px solid rgba(58,124,165,0.5);
    color: #cfe0ef !important;
    padding: 4px 11px;
    border-radius: 16px;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    margin: 3px 5px 3px 0;
}

.sidebar-footer {
    font-size: 0.8rem !important;
    color: #6f81a0 !important;
    text-align: center;
    margin-top: 0.5rem;
}

/* ---------- Buttons ---------- */
div.stButton > button {
    background: linear-gradient(135deg, #2D5F8A, #1E3A5F);
    color: #fff;
    font-weight: 700;
    border-radius: 10px;
    border: none;
    padding: 0.85rem 1.2rem;
    font-size: 1.15rem;
    transition: all 0.15s ease;
}

div.stButton > button:hover {
    opacity: 0.92;
    box-shadow: 0 4px 14px rgba(30,58,95,0.35);
}

/* ---------- Inputs ---------- */
div[data-baseweb="input"] input {
    font-size: 1.1rem !important;
    padding: 0.7rem !important;
}

/* ---------- Tabs ---------- */
button[data-baseweb="tab"] {
    font-size: 1.1rem !important;
    font-weight: 600 !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------
# Sidebar
# ---------------------------
with st.sidebar:

    st.markdown("""
    <div class="sidebar-brand">
        <div class="sidebar-brand-icon">AI</div>
        <div>
            <div class="sidebar-brand-text">Research Pipeline</div>
            <div class="sidebar-brand-sub">Multi-agent system</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-panel">
        <div class="sidebar-panel-title">How It Works</div>
        <div class="sidebar-step">
            <div class="sidebar-step-num">1</div>
            <div class="sidebar-step-body">
                <div class="sidebar-step-name">Search Agent</div>
                <div class="sidebar-step-desc">Gathers relevant sources</div>
            </div>
        </div>
        <div class="sidebar-step">
            <div class="sidebar-step-num">2</div>
            <div class="sidebar-step-body">
                <div class="sidebar-step-name">Reader Agent</div>
                <div class="sidebar-step-desc">Extracts key content</div>
            </div>
        </div>
        <div class="sidebar-step">
            <div class="sidebar-step-num">3</div>
            <div class="sidebar-step-body">
                <div class="sidebar-step-name">Writer Agent</div>
                <div class="sidebar-step-desc">Drafts the report</div>
            </div>
        </div>
        <div class="sidebar-step">
            <div class="sidebar-step-num">4</div>
            <div class="sidebar-step-body">
                <div class="sidebar-step-name">Critic Agent</div>
                <div class="sidebar-step-desc">Reviews and refines</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="sidebar-panel">
        <div class="sidebar-panel-title">Session</div>
        <div style="font-size:0.95rem; color:#cfd8e6;">{datetime.now().strftime("%B %d, %Y")}</div>
        <div style="font-size:0.95rem; color:#cfd8e6;">{datetime.now().strftime("%I:%M %p")}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-panel">
        <div class="sidebar-panel-title">Built With</div>
        <span class="sidebar-tag">LangChain</span>
        <span class="sidebar-tag">Mistral AI</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-footer">Autonomous Research Engine</div>', unsafe_allow_html=True)

# ---------------------------
# Header
# ---------------------------
st.markdown(f"""
<div class="hero">
    <div class="hero-title">Multi-Agent Research System</div>
    <div class="hero-subtitle">Turn any topic into a structured, source-backed research report — fully automated.</div>
    <div class="pipeline-flow">
        <div class="flow-step">Search</div>
        <div class="flow-arrow">&rarr;</div>
        <div class="flow-step">Read</div>
        <div class="flow-arrow">&rarr;</div>
        <div class="flow-step">Write</div>
        <div class="flow-arrow">&rarr;</div>
        <div class="flow-step">Critique</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------------------
# Input
# ---------------------------
input_col, button_col = st.columns([4, 1])

with input_col:
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Artificial Intelligence in Healthcare",
        label_visibility="collapsed"
    )

with button_col:
    run_button = st.button("Generate Report", use_container_width=True)

# ---------------------------
# Run Pipeline
# ---------------------------
if run_button:

    if topic.strip() == "":
        st.warning("Please enter a research topic to continue.")
        st.stop()

    progress = st.progress(0, text="Initializing pipeline...")

    try:
        progress.progress(15, text="Search Agent is gathering sources...")
        state = run_research_pipeline(topic)
        progress.progress(100, text="Done")
        progress.empty()

        st.markdown(
            f'<span class="status-pill">Report generated for "{topic}"</span>',
            unsafe_allow_html=True
        )
        st.write("")

        tab_report, tab_feedback, tab_sources = st.tabs(
            ["Final Report", "Critic Feedback", "Research Trail"]
        )

        # ---- Final Report ----
        with tab_report:
            st.markdown(
                f'<div class="report-box">{state["report"]}</div>',
                unsafe_allow_html=True
            )
            st.write("")
            st.download_button(
                label="Download Report (.txt)",
                data=state["report"],
                file_name=f"{topic.strip().replace(' ', '_')}_research_report.txt",
                mime="text/plain",
                use_container_width=False
            )

        # ---- Critic Feedback ----
        with tab_feedback:
            st.markdown(
                f'<div class="feedback-box">{state["feedback"]}</div>',
                unsafe_allow_html=True
            )

        # ---- Sources / Trail ----
        with tab_sources:
            with st.expander("Raw Search Results", expanded=False):
                st.write(state["search_results"])

            with st.expander("Scraped Content", expanded=False):
                st.write(state["scraped_content"])

    except Exception as e:
        st.error(f"**Something went wrong**\n\n{e}")

else:
    st.markdown("""
    <div class="card" style="text-align:center; padding: 3.5rem 2rem;">
        <div style="font-weight:700; font-size:1.4rem; color:#1f2937; margin-bottom:0.5rem;">
            Enter a topic above to get started
        </div>
        <div style="color:#6b7684; font-size:1.05rem;">
            The pipeline will search, read, write, and critique a full research report for you.
        </div>
    </div>
    """, unsafe_allow_html=True)