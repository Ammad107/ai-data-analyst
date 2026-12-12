# Technical architecture and design decisions

## Components

| Component | Responsibility |
|---|---|
| app.py | Streamlit input, dataset scope, local engine, evidence formatter, session state and visualization |
| agent_v4.py | Gemini client, typed function declarations, LangGraph reasoning/execution cycle, evidence and stop limits |
| evaluate_agent.py | Offline regression checks and saved JSON/Markdown report |
| Pandas | Deterministic aggregation and grouping |
| Plotly | Rendering calculated chart data |

## Agent control flow

```mermaid
stateDiagram-v2
    [*] --> Reason
    Reason --> Execute: tool request within limits
    Execute --> Reason: tool results or errors
    Reason --> Final: answer or reserved synthesis
    Reason --> Incomplete: API error or exhausted budget
    Final --> [*]
    Incomplete --> [*]
```

A task is bounded to five model calls and ten tool executions. The last model-call slot is reserved for synthesis when needed. HTTP timeout is configured at 60 seconds with limited retry settings; this is not a guaranteed end-to-end deadline. Tool calls are constrained by declared names and validated parameters rather than generated executable code.

## Tool contracts

| Tool | Inputs / output |
|---|---|
| inspect_data | Dataset schema, counts, missing values and duplicates |
| aggregate | Column, operation and optional grouping; sum, mean, min, max, median or count; up to 20 grouped results |
| compare_difference | Two distinct numeric columns and group; difference, ratios, complete-row totals and excluded rows |
| create_chart | Bar/line, metric, group and operation; returns actual chart data; ordered axis for line |

## Reliability and data boundaries

Local mode is independent of Gemini; it is manually selected rather than automatically rerunning a failed AI question. It accepts explicit column mappings, excludes invalid/non-finite comparison rows and reports undefined margins. AI and local implementations have separate validation paths; offline results do not prove all AI tools handle edge cases equally. The AI agent can still misinterpret valid calculations. No arbitrary code execution is exposed.

Evidence is retained when synthesis fails. Compatible imported Markdown evidence can be formatted locally but is not authenticated or checked against the current dataset. Never treat imported evidence as verified analysis. Reports with no successful tool output are incomplete.

History stores up to five analyses in Streamlit session state. Dataset/mode changes clear history. Optional follow-up prompt context is taken from completed evidence, not durable memory. The user must consent before Gemini receives question, schema, selected values or summaries. Local mode runs on the Streamlit host. Keys belong only in environment variables / hosted secrets. Public access needs authentication, quotas and stricter security controls.

## Trade-offs
- One bounded agent rather than multiple agents: simpler execution and debugging.
- Allowlisted operations rather than unrestricted Python/SQL: reduced execution risk, narrower analytical scope.
- Local calculations rather than LLM arithmetic: reproducible numerical evidence.
- Session state rather than external database: reduced deployment complexity, no persistent collaboration.
- Report fallbacks rather than repeated API retries: retain partial value without hiding incomplete synthesis.
