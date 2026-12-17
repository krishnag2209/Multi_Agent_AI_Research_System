"""Run from the project folder with `python -m streamlit run app.py`."""

import json
import logging
from html import escape

import streamlit as st

logger = logging.getLogger(__name__)

EXAMPLES = {
    "Markets & conflict": "How do geopolitical conflicts affect global stock markets?",
    "AI in healthcare": "How is generative AI being used in healthcare, and what risks remain?",
    "Grid-scale batteries": "Which battery technologies are most promising for grid-scale energy storage?",
}

st.set_page_config(page_title="Multi-Research Agent", page_icon="✦", layout="wide")

st.html("""
<style>
    html { color-scheme: light; }
    .stApp {
        --ink: #25223c;
        --muted: #625d77;
        --accent: #573ac4;
        --border: #e3dff0;
        background: #f7f6fb;
        color: var(--ink);
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stMainBlockContainer"] {
        max-width: 72rem;
        padding: 2.7rem 2.5rem 4rem;
    }
    .stApp p, .stApp label, .stApp h1, .stApp h2, .stApp h3, .stApp h4 {
        color: var(--ink);
    }
    .brand {
        display: flex;
        align-items: center;
        gap: .65rem;
        font-size: .92rem;
        font-weight: 750;
        letter-spacing: -.02em;
        margin-bottom: .35rem;
    }
    .brand-mark {
        width: 2.05rem;
        height: 2.05rem;
        border-radius: .65rem;
        display: grid;
        place-items: center;
        font-size: 1.1rem;
        color: white;
        background: #302650;
    }
    .hero {
        display: grid;
        grid-template-columns: 1.35fr 1fr;
        overflow: hidden;
        min-height: 18rem;
        border-radius: 1.55rem;
        background: #242039;
        color: white;
    }
    .hero-copy { padding: 2.7rem 1rem 2.65rem 3rem; z-index: 1; }
    .hero h1 {
        padding: 0;
        margin: 0 0 1.05rem;
        color: #fff;
        font: 400 clamp(2.65rem, 5.1vw, 4.55rem)/.99 Georgia, serif;
        letter-spacing: -.055em;
    }
    .hero h1 em { color: #cbbaff; font-weight: 400; }
    .hero p { color: #e1dced; max-width: 25rem; margin: 0; line-height: 1.55; }
    .hero-art {
        position: relative;
        isolation: isolate;
        overflow: hidden;
        background:
            radial-gradient(circle at 56% 47%, #624b9e 0%, transparent 60%),
            radial-gradient(#aea0de55 1px, transparent 1px) 0 0 / 18px 18px;
        mask-image: linear-gradient(to right, transparent, #000 16%);
    }
    .orbit {
        position: absolute;
        left: 53%;
        top: 51%;
        width: 18rem;
        aspect-ratio: 1;
        border: 1px solid #aa94e75e;
        border-radius: 50%;
        transform: translate(-50%, -50%);
        box-shadow: 0 0 0 1.6rem #c7b4ff0b, inset 0 0 0 1.55rem #c7b4ff13;
    }
    .orbit::before, .orbit::after {
        content: "";
        position: absolute;
        width: .55rem;
        height: .55rem;
        border-radius: 50%;
        background: #dacaff;
        box-shadow: 0 0 1rem #bd98ff;
    }
    .orbit::before { left: 8%; top: 21%; }
    .orbit::after { right: 13%; bottom: 15%; }
    .sheet {
        position: absolute;
        top: 50%;
        left: 53%;
        width: 7.75rem;
        height: 10.3rem;
        border-radius: .85rem;
    }
    .sheet.back {
        background: #9174df;
        border: 1px solid #cebaff;
        transform: translate(-41%, -48%) rotate(14deg);
    }
    .sheet.front {
        background: linear-gradient(155deg, #fcfaff, #cbb8ff);
        transform: translate(-58%, -50%) rotate(-12deg);
        box-shadow: 0 .85rem 2rem #19112865;
        padding: 1.1rem;
    }
    .sheet-mark {
        display: grid;
        place-items: center;
        border-radius: .45rem;
        width: 2rem;
        height: 2rem;
        background: #e2d7ff;
        color: #5539a0;
        font-size: 1.35rem;
    }
    .sheet-line {
        display: block;
        height: .3rem;
        border-radius: 1rem;
        background: #9b82d7;
        margin-top: .65rem;
    }
    .sheet-line.short { width: 59%; }

    .st-key-query_card, .st-key-results_card {
        background: #fff;
        border: 1px solid var(--border);
        border-radius: 1.25rem;
        padding: 1.5rem 1.65rem;
        box-shadow: 0 .35rem 1.3rem #352b6110;
    }
    .query-title {
        font-size: 1.31rem;
        font-weight: 750;
        line-height: 1.25;
        letter-spacing: -.035em;
    }
    .st-key-query_card [data-testid="stForm"] { padding: 0; }
    .st-key-query_card textarea {
        background: #f9f8fd;
        color: var(--ink);
        font-size: 1rem;
    }
    .st-key-query_card textarea::placeholder { color: #6f6786; opacity: 1; }
    .st-key-query_card [data-baseweb="textarea"] {
        border: 1px solid #dcd5ef;
        border-radius: .65rem;
        background: #f9f8fd;
    }
    .st-key-query_card [data-baseweb="textarea"]:focus-within {
        border-color: var(--accent);
        box-shadow: 0 0 0 3px #e4dcff;
    }
    .st-key-query_card [data-testid="stFormSubmitButton"] button {
        background: var(--accent);
        border: 1px solid var(--accent);
        border-radius: .65rem;
        min-height: 2.65rem;
        color: white;
    }
    .st-key-query_card [data-testid="stFormSubmitButton"] button p { color: white; font-weight: 650; }
    .st-key-query_card [data-testid="stFormSubmitButton"] button { padding-inline: 1.1rem; }
    .st-key-query_card [data-testid="stFormSubmitButton"] button:hover { background: #4730a8; }
    .st-key-examples button, .st-key-results_card [data-testid="stDownloadButton"] button {
        min-height: 2.15rem;
        background: #f4efff;
        border: 1px solid #e8defe;
        border-radius: 2rem;
        color: #49339a;
        padding: .24rem .85rem;
    }
    .st-key-examples button p, .st-key-results_card [data-testid="stDownloadButton"] p {
        font-size: .86rem;
        color: #49339a;
        font-weight: 650;
    }
    .st-key-examples button:hover, .st-key-results_card [data-testid="stDownloadButton"] button:hover {
        background: #e9ddff;
        border-color: #cbb6fc;
    }
    .st-key-examples [data-testid="stHtml"] { width: max-content; }
    .example-label { color: var(--muted); font-size: .83rem; padding-right: .12rem; }
    .workflow {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        border: 1px solid var(--border);
        border-radius: 1rem;
        background: #f0edf8;
    }
    .workflow-step {
        display: flex;
        align-items: flex-start;
        gap: .65rem;
        padding: 1.05rem .95rem;
    }
    .workflow-step + .workflow-step { border-left: 1px solid var(--border); }
    .step-icon {
        display: grid;
        place-items: center;
        flex: 0 0 1.9rem;
        height: 1.9rem;
        border-radius: .55rem;
        background: #e4dcfa;
        color: #49339a;
        font-size: 1rem;
    }
    .workflow-step strong { display: block; font-size: .88rem; }
    .workflow-step small { color: var(--muted); font-size: .76rem; }
    .result-label { color: #5337ad; font-size: .85rem; font-weight: 720; }
    .result-title {
        margin: .3rem 0 0;
        color: var(--ink);
        font: 400 clamp(1.6rem, 3.2vw, 2.6rem)/1.15 Georgia, serif;
        letter-spacing: -.035em;
        overflow-wrap: anywhere;
    }
    .st-key-results_card [data-baseweb="tab-list"] { gap: .45rem; }
    .st-key-results_card [role="tab"] { padding: .25rem .55rem; }
    .st-key-results_card [role="tab"] p { color: var(--muted); font-weight: 620; }
    .st-key-results_card [role="tab"][aria-selected="true"] p { color: var(--accent); }
    .st-key-results_card [data-baseweb="tab-highlight"] { background: var(--accent) !important; }
    .st-key-results_card [role="tabpanel"] { padding-top: 1rem; }
    .st-key-article {
        max-width: 49rem;
        margin: .65rem auto 0;
        overflow-wrap: anywhere;
    }
    .st-key-article h1, .st-key-article h2, .st-key-article h3 {
        font-family: Georgia, serif;
        letter-spacing: -.025em;
    }
    .st-key-article p, .st-key-article li { line-height: 1.75; }
    .st-key-article a { color: var(--accent); }
    .stApp button:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }

    @media (max-width: 780px) {
        [data-testid="stMainBlockContainer"] { padding: 2.65rem 1rem 2rem; }
        .hero-copy { padding: 2rem 0 2rem 1.5rem; }
        .hero h1 { font-size: clamp(2.4rem, 6.9vw, 3.8rem); }
        .workflow { grid-template-columns: repeat(2, 1fr); }
        .workflow-step:nth-child(3) { border-left: 0; }
        .workflow-step:nth-child(n+3) { border-top: 1px solid var(--border); }
        .st-key-query_card, .st-key-results_card { padding: 1.15rem; }
    }
    @media (max-width: 510px) {
        .hero { grid-template-columns: 1fr; min-height: auto; }
        .hero-copy { padding: 1.7rem 1.35rem 1.4rem; }
        .hero-art {
            height: 8rem;
            mask-image: linear-gradient(to bottom, transparent, #000 23%);
        }
        .orbit { left: 66%; width: 12rem; }
        .sheet { left: 66%; scale: .65; }
        .workflow-step { padding: .8rem .6rem; gap: .4rem; }
    }
</style>
""")

st.html("""
<div class="brand">
    <span class="brand-mark" aria-hidden="true">✦</span>
    <span>Multi-Research Agent</span>
</div>
""")

has_results = "research_run" in st.session_state
if not has_results:
    st.html("""
    <section class="hero">
        <div class="hero-copy">
            <h1>Research starts<br>with a <em>question.</em></h1>
            <p>Explore a topic and get a research report, the source material,
            and a critique you can review.</p>
        </div>
        <div class="hero-art" aria-hidden="true">
            <div class="orbit"></div>
            <div class="sheet back"></div>
            <div class="sheet front">
                <span class="sheet-mark">✦</span>
                <span class="sheet-line"></span>
                <span class="sheet-line short"></span>
                <span class="sheet-line"></span>
                <span class="sheet-line short"></span>
            </div>
        </div>
    </section>
    """)


def result_text(value: object) -> str:
    """Convert pipeline strings and LangChain message blocks to Markdown."""
    content = getattr(value, "content", value)
    if content is None:
        return ""
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        paragraphs = []
        for block in content:
            if isinstance(block, str):
                paragraphs.append(block)
            elif isinstance(block, dict) and block.get("type") in {"text", "output_text"}:
                text = block.get("text")
                if isinstance(text, str):
                    paragraphs.append(text)
        if paragraphs or content is not value:
            return "\n\n".join(paragraphs).strip()
    return json.dumps(content, ensure_ascii=False, indent=2, default=str)


def show_content(value: object, empty_message: str) -> None:
    body = result_text(value)
    if body:
        st.markdown(body)
    else:
        st.info(empty_message)


def use_example(question: str) -> None:
    st.session_state["research_topic"] = question


with st.container(key="query_card"):
    heading = "Start a new search" if has_results else "What are you researching?"
    st.html(f'<div class="query-title">{heading}</div>')
    with st.form("research_form", border=False):
        topic = st.text_area(
            "Research topic",
            key="research_topic",
            label_visibility="collapsed",
            placeholder="e.g. How do geopolitical conflicts affect stock markets?",
            height=78,
        )
        submitted = st.form_submit_button("Run research  →", type="primary")
    if not has_results:
        with st.container(key="examples", horizontal=True, vertical_alignment="center"):
            st.html('<span class="example-label">Try an example</span>')
            for label, question in EXAMPLES.items():
                st.button(label, on_click=use_example, args=(question,))

if submitted:
    topic = topic.strip()
    if not topic:
        st.warning("Enter a research topic to start.")
    else:
        try:
            with st.spinner("Gathering sources and preparing your report…"):
                from pipeline import run_research_pipeline

                results = run_research_pipeline(topic)
        except Exception as error:
            logger.exception("Research pipeline failed")
            st.error("This run failed. See the terminal for the full error.")
            if isinstance(error, AttributeError) and "'NoneType' object has no attribute 'invoke'" in str(error):
                st.caption("Check that each agent builder returns an agent and both chains are initialized.")
        else:
            st.session_state["research_run"] = (topic, results)
            st.rerun()

if has_results:
    completed_topic, results = st.session_state["research_run"]
    with st.container(key="results_card"):
        st.html(f"""
        <div class="result-label">Latest research</div>
        <h1 class="result-title">{escape(completed_topic)}</h1>
        """)
        report_tab, critic_tab, search_tab, reader_tab = st.tabs(
            ["Report", "Critic feedback", "Search results", "Scraped content"]
        )
        with report_tab:
            report = result_text(results.get("report"))
            if report:
                st.download_button(
                    "Download Markdown",
                    data=report,
                    file_name="research_report.md",
                    mime="text/markdown",
                    on_click="ignore",
                )
                with st.container(key="article"):
                    st.markdown(report)
            else:
                st.info("The writer returned an empty report.")
        with critic_tab:
            show_content(results.get("feedback"), "The critic returned no feedback.")
        with search_tab:
            show_content(results.get("search_results"), "The search agent returned no results.")
        with reader_tab:
            show_content(results.get("scraped_content"), "The reader returned no content.")
else:
    st.html("""
    <div class="workflow" aria-label="Research workflow">
        <div class="workflow-step">
            <span class="step-icon" aria-hidden="true">⌕</span>
            <span><strong>Search</strong><small>Find relevant sources</small></span>
        </div>
        <div class="workflow-step">
            <span class="step-icon" aria-hidden="true">▤</span>
            <span><strong>Read</strong><small>Extract source material</small></span>
        </div>
        <div class="workflow-step">
            <span class="step-icon" aria-hidden="true">✎</span>
            <span><strong>Write</strong><small>Draft the report</small></span>
        </div>
        <div class="workflow-step">
            <span class="step-icon" aria-hidden="true">✓</span>
            <span><strong>Review</strong><small>Return critic feedback</small></span>
        </div>
    </div>
    """)
