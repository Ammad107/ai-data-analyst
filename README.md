<div align="center">

# Agentic Analytics
### From raw data to decisions.

**Autonomous AI Data Analyst | Evidence-first business intelligence**

An AI-assisted analytics workspace that turns business questions and tabular datasets into calculated evidence, interactive charts and downloadable reports — with a deterministic, zero-LLM alternative when AI is unavailable.

![Python](https://img.shields.io/badge/Python-3.13-51268A?style=flat-square) ![Streamlit](https://img.shields.io/badge/Streamlit-UI-51268A?style=flat-square) ![Gemini](https://img.shields.io/badge/Gemini-LLM-51268A?style=flat-square) ![LangGraph](https://img.shields.io/badge/LangGraph-Orchestration-51268A?style=flat-square) ![Plotly](https://img.shields.io/badge/Plotly-Visualizations-51268A?style=flat-square) ![Offline tests](https://img.shields.io/badge/Offline_tests-17%2F17-238636?style=flat-square)

[Open Streamlit deployment](https://ai-cooldata-analyst.streamlit.app/) · [Product case study](portfolio/product_case_study.md) · [Evaluation report](evaluation/offline_report.md)

**Ammad | AI Product Manager portfolio project**

</div>

> Release note: the linked Streamlit address is the existing deployment target. This release is verified locally; the updated hosted application and its Gemini configuration must be checked after deployment. Local mode requires no Gemini key.

![Agentic Analytics workspace](screenshots/01-workspace.png)
*Actual local V8 application screenshot.*

## Product at a glance

| Problem | Product response |
| --- | --- |
| Business users spend time manually exploring spreadsheets | Guided local analytics and natural-language questions in AI mode |
| LLMs can invent numbers | Python tools calculate results and expose evidence |
| API limits can interrupt analysis | Preserve successful evidence; offer local analysis as an independent alternative |
| Charts without context are hard to trust | Show grouped calculations, source limitations and execution metadata |

**Target users (hypotheses):** business analysts, product managers, founders and operations teams working with CSV or Excel data. No customer interviews or production adoption are claimed.

## Key capabilities

- CSV/XLSX ingestion, dataset preview, schema inspection and missing/duplicate detection.
- Optional exclusion of exact duplicate rows without overwriting the original file.
- Bounded autonomous Gemini tool selection orchestrated with LangGraph.
- Aggregation, grouped comparisons, revenue-minus-cost calculations and bar/line chart tools.
- Deterministic local totals, comparisons and monthly trends without an LLM.
- Calculated KPI cards, interactive Plotly charts and visible tool evidence.
- Markdown report and JSON tool-evidence exports.
- Recovery of compatible saved evidence after an incomplete AI run; imported evidence is not independently verified against the current dataset.
- Last five analyses in session history, optional same-dataset follow-up context, no persistent memory.

## Two modes, one workspace

| | Local analytics | Autonomous Gemini agent |
| --- | --- | --- |
| Input | User-selected columns | Natural-language question |
| Execution | Deterministic Pandas functions | LLM-selected allowlisted tools |
| Charts/reports | Yes | Yes, when evidence is available |
| Gemini calls | 0 | Up to 5 model calls / 10 tool executions per question |
| Availability | Independent of Gemini quota | Subject to model availability, quota and latency |

## Architecture

```mermaid
flowchart TD
    U[CSV or XLSX + user request] --> S[Streamlit workspace]
    S --> D[Dataset profiling / optional deduplication]
    D --> M{Analysis mode}
    M --> L[Local Pandas calculations]
    M --> A[Gemini reasoning node]
    A -->|Tool request within budget| T[Allowlisted Python tools]
    T -->|Calculated results| A
    A -->|Final answer or incomplete run| E[Evidence and status]
    L --> E
    E --> R[Report / Plotly charts / KPI cards]
    E --> H[Session history / export]
    E -->|Incomplete synthesis| F[Local evidence formatter if results exist]
    F --> R
```

The agent can choose `inspect_data`, `aggregate`, `compare_difference` and `create_chart`. It cannot execute arbitrary Python or SQL. Final report synthesis is not a formal independent verifier. [Architecture details](portfolio/architecture.md)

## Demonstration: synthetic sales analytics

The reproducible example contains 1,200 rows, seven columns, four products and twelve months of 2025 sales.

| Metric | Calculated result |
| --- | ---: |
| Revenue | 3,043,128.75 |
| Recorded cost | 1,962,560.00 |
| Revenue minus recorded cost | 1,080,568.75 |
| Weighted margin | 35.51% |
| Highest-revenue product | Laptop |
| Highest-margin product | Accessories (58.38%) |

Amounts are in unspecified dataset units, not assumed currency. Profit is revenue less recorded cost, not necessarily net profit.

![Profitability comparison](screenshots/02-profitability.png)
![Calculated evidence](screenshots/03-calculated-evidence.png)
![Monthly revenue trend](screenshots/04-monthly-trend.png)
*Actual screenshots from the earlier V6 local-analysis run on the same synthetic dataset. V8 retains the underlying local analytics workflow.*

## Evaluation and iteration

| Evidence | Result | Scope |
| --- | --- | --- |
| Offline regression suite | **17/17 passed** | Deterministic helpers, simulated recovery/context and synthetic CSV benchmark |
| V2 live sample run | 5 model calls, 4 tools | Incomplete: budget exhausted |
| V3 live sample run | 3 model calls, 2 tools | Completed; correct sample totals |
| V4 larger live run | 1,200 rows; correct product and monthly evidence | Final synthesis incomplete (HTTP 429) |
| V6 local alternative | Matching product and monthly results | No Gemini calls |

The V2-to-V3 comparison is one observed pair of runs, not a statistically established performance gain. The offline pass rate is not LLM accuracy. Live model reliability, browser interaction, security and chart relevance need further evaluation.

Reproduce the offline suite:

```bash
python evaluate_agent.py --csv datasets/agentic_analytics_test_sales.csv
```

[Full test report](evaluation/offline_report.md) · [Machine-readable results](evaluation/offline_results.json)

## Run locally

Python 3.13 was used in the local development environment. In Windows PowerShell:

```powershell
git clone https://github.com/Ammad107/ai-data-analyst.git
cd ai-data-analyst
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open `http://localhost:8501`. Select **Local analysis (no API)** to try the built-in five-row sample or upload `datasets/agentic_analytics_test_sales.csv`. Select `revenue`, `cost`, `product` and `month` for the larger example.

For autonomous mode only, create a private `.env` file in the project root:

```dotenv
GEMINI_API_KEY=your_private_key
GEMINI_MODEL=gemini-3.5-flash
```

The listed model was used during development; choose an available compatible Gemini model for your own account. Never commit the key. In hosted deployments use server-side secrets/environment variables. Use non-sensitive datasets only: questions, schema, summaries and selected tool results may be sent to Gemini after consent. Local mode processes data on the Streamlit host, which is your machine for a local run and a remote server for a hosted run.

Example AI question: `Compare revenue and profit by product and visualize the results.`

## Repository layout

```text
app.py                  # Streamlit workspace and local analytics
agent_v4.py             # Bounded Gemini + LangGraph tool execution
evaluate_agent.py       # Offline regression suite
requirements.txt        # Tested dependency versions
datasets/               # Synthetic demo dataset
evaluation/             # Offline reports and JSON results
portfolio/              # PRD, architecture, case study, roadmap
screenshots/            # Actual local product screenshots
```

## Product management documentation

- [PRD](portfolio/PRD.md): problem, personas, scope, acceptance criteria and risks.
- [Architecture](portfolio/architecture.md): runtime flow, tool contracts and reliability decisions.
- [Case study](portfolio/product_case_study.md): iterations, trade-offs and evidence.
- [Roadmap](portfolio/roadmap.md): prioritized next steps and proposed metrics.

## Limitations and next steps

This is a portfolio prototype, not an enterprise-certified analytics service. Files are limited to 10 MB, 100,000 rows and 100 columns; categorical outputs are generally limited to 20 groups, and the AI line-chart tool supports at most 20 groups. Missing values are not silently imputed. Session history resets when dataset or mode changes and does not persist across sessions. Imported reports are unverified. AI output can be wrong and recommendations require human review. No authentication, multi-tenant governance, persistent database, forecasting or general-purpose code execution is implemented. Public autonomous mode needs abuse controls and a quota policy before broad use.

## Project contribution

AI Product Manager portfolio work by Ammad: product framing, iterative implementation with AI coding assistance, local execution, sample and larger-dataset testing, failure diagnosis, evidence-first UX and reproducible evaluation. Built using open-source libraries and Google's Gemini API; no claim of independently building those underlying technologies.
