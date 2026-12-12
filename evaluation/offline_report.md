# Agentic Analytics â€” Offline evaluation

Offline deterministic helper regression tests, including simulated recovery and history. Not a live LLM, LangGraph, browser, security or chart relevance benchmark.

**Result:** 17/17 passed Â· 0 failed Â· 0 Gemini calls.

| Test | Result |
|---|---|
| Sample: revenue, cost, profit and weighted margin | PASS |
| Sample: grouped profit | PASS |
| Sample: zero model calls reported | PASS |
| Data profile: missing values and duplicates | PASS |
| Incomplete rows: explicitly excluded from comparison | PASS |
| Non-finite input: excluded from comparison | PASS |
| Zero revenue: undefined margin handled | PASS |
| Invalid metric: rejected | PASS |
| Same metric and cost: rejected | PASS |
| Monthly trend: sorted dates and invalid-date exclusion | PASS |
| Bar chart evidence: group truncation disclosed | PASS |
| Simulated HTTP 429: saved-evidence recovery and disclaimer | PASS |
| No saved evidence: malformed recovery input rejected | PASS |
| Financial KPI cards: unambiguous totals only | PASS |
| Follow-up context: completed evidence only (simulated history) | PASS |
| Source dataframe: local analysis does not mutate input | PASS |
| Original synthetic CSV: totals and 12-month trend benchmark | PASS |

## Limitations
Live model tool selection, final-answer accuracy, API latency, browser behavior and persistent memory were not evaluated.
The recovery and context tests use simulated inputs; they do not reproduce a live service failure.
The optional sales benchmark is synthetic, not customer data.
