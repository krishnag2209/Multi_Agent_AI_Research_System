# Multi-Research Agent

Turn a research question into a Markdown report with a Python pipeline that searches the web, reads a selected source, drafts a report, and generates critic feedback. Run it in Streamlit to inspect each stage, or use the command line from the project folder.

## What you can do

- Enter your own question or start with a clickable example in Streamlit.
- Examine the report, critic feedback, search results, and scraped content in separate tabs.
- Download the report as `research_report.md`.
- Run the same pipeline from the terminal or call `run_research_pipeline(topic)` from Python.

## How it works

```mermaid
flowchart TD
    Q["Research question"] --> S["Search agent"]
    S --> R["Reader agent"]
    S --> W["Writer chain"]
    R --> W
    W --> C["Critic chain"]
```

| Stage | What it does | Returned key |
| --- | --- | --- |
| Search | Uses Tavily to find information relevant to the question. | `search_results` |
| Read | Selects a URL from the search summary and extracts page content. | `scraped_content` |
| Write | Combines the search and reader outputs into a report. | `report` |
| Review | Evaluates the draft and returns feedback alongside it. | `feedback` |

The project uses **LangChain** agents and runnable chains, **Groq** and **Google Gemini** for model calls, **Tavily** for search, **Requests** and **Beautiful Soup** for page extraction, and **Streamlit** for the web UI.

## Local setup

Clone or download the repository and open its root folder in your terminal. Python 3.12 is recommended.

### 1. Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS or Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
python -m pip install --upgrade streamlit rich
```

### 3. Configure API keys

Create a local `.env` file beside `pipeline.py`. Replace the placeholders with your provider keys. If your local code uses custom variable names, match the names in `agents.py` and `tools.py`.

```dotenv
GROQ_API_KEY=your_groq_key
GOOGLE_API_KEY=your_google_ai_studio_key
TAVILY_API_KEY=your_tavily_key
```

Keep `.env` and `.venv/` in `.gitignore` before pushing to GitHub.

## Run the project

### Streamlit

```bash
python -m streamlit run app.py
```

Open the local URL shown in the terminal. Enter a question such as **How do geopolitical conflicts affect global stock markets?**, then select **Run research**. Open **Report** for the draft and download. Use the other tabs to review the feedback and source material.

### Command line

```bash
python pipeline.py
```

Enter your topic when prompted. The terminal prints the outputs from all four stages.

## Project structure

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit interface and report download |
| `pipeline.py` | Runs the four stages in order and returns their outputs |
| `agents.py` | Defines agent builders and the writer and critic chains |
| `tools.py` | Defines the web search and page extraction tools |
| `requirements.txt` | Lists Python dependencies |
| `test.py` | Local testing script |
| `README.md` | Project overview and setup instructions |

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `NoneType` has no attribute `invoke` | Read the traceback for the failing stage. If it points to `search_agent.invoke`, verify that `build_search_agent()` returns the constructed agent. Apply the same check to the reader or chains if the traceback points there. |
| The reader cannot find a URL | The current pipeline passes only the first 200 characters of the search summary to the reader. Check whether that excerpt includes a complete URL. |
| Authentication or model error | Check the key for the failing provider and confirm that the model configured in `agents.py` is available to your account. |
| Streamlit fails to start | Run the install and launch commands from the same virtual environment and confirm that `app.py` is in the current folder. |
