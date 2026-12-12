# Product case study — Agentic Analytics

**Ammad | AI Product Manager portfolio**

## Executive summary
Agentic Analytics explores how to make AI-assisted spreadsheet analysis useful and trustworthy even when model services are unreliable. The prototype combines a Gemini/LangGraph agent, deterministic analytical functions and a local mode that does not require the LLM. The project was implemented iteratively with AI coding assistance, run locally and evaluated using reproducible synthetic data.

## Discovery and strategy
The target job is turning raw business datasets into reviewable analytical evidence. Personas are hypotheses: business analysts, product managers and founders. We prioritized numerical correctness, task completion and readable evidence over unrestricted agent capabilities. No real customer discovery or measured adoption is claimed.

## Iteration evidence

| Iteration | Observation | Product decision |
|---|---|---|
| V1 | Tool calling worked on five sales rows; output over-interpreted row counts and cost-based returns | Add explicit orchestration and evidence constraints |
| V2 | API waiting and a five-call budget exhausted before synthesis | Add progress, timeout controls and reserve synthesis budget |
| V3 | Completed the sample in three model calls and two tool calls with correct totals | Consolidate profitability into one tool; retain bounded loop |
| V4 | Streamlit charts and reports worked on sample; 1,200-row run calculated correct evidence but final synthesis hit HTTP 429 | Make partial status and evidence visible |
| V5–V6 | Recovery relied on saved evidence; subsequent 429 returned no evidence | Add independent local analysis, not just report recovery |
| V7–V8 | Need to revisit results and clarify interface | Add session history, optional deduplication, financial KPI cards and redesigned workspace |

V2 and V3 were individual observed runs, not a controlled latency or efficiency benchmark. V2 used 5 model calls; V3 used 3 (40% fewer in this observed pair).

## Demonstration and evaluation
On the synthetic 1,200-row sales file, revenue was 3,043,128.75; recorded cost 1,962,560; difference 1,080,568.75; weighted margin 35.51%. Product comparisons and a 12-month chart matched the reference. The AI run did not produce its final synthesis; the local alternative delivered calculations independently. November had the highest monthly revenue (279,337.50); June the lowest (232,256.25).

The final app passed 17/17 offline checks on the user's machine, including missing/duplicate detection, invalid inputs, finite values, undefined margins, sorted monthly data, group truncation, simulated failure recovery, simulated follow-up context and the synthetic CSV benchmark. This is not a measurement of overall LLM accuracy or enterprise readiness. See [test report](../evaluation/offline_report.md).

## Product metrics and release decisions
Proposed North Star: share of initiated analytical tasks producing a user-accepted, evidence-backed answer within budget. Pair with numerical accuracy, unsupported-claim rate, task completion, latency, API errors, cost per task and chart relevance. Track local and autonomous modes separately. No live user metrics or ROI savings have been measured.

## Learnings
The user experience depends on more than model intelligence. Explicit tool budgets, defensible calculations, honest incomplete states, and independent local analytics preserve useful results when the model fails. The next milestone is live evaluation and hosted release verification, not additional agent complexity.
