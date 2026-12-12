# Product Requirements Document — Agentic Analytics

**Owner:** Ammad | **Stage:** locally validated portfolio prototype | **Release:** V8 workspace + V4 agent

## Problem and opportunity
Spreadsheet analysis is slow for users who lack scripting skills. LLM-only answers can be inaccurate, and API failures can destroy the value of an otherwise successful calculation. The product should reduce the effort needed to reach interpretable, reviewable evidence without sacrificing control over data or numerical correctness.

## Personas and jobs to be done
These are discovery hypotheses, not interview findings.

| Persona | Job to be done |
|---|---|
| Product manager | When reviewing performance data, find the largest differences and trends to prioritize investigation. |
| Business analyst | When receiving a new dataset, inspect quality and calculate repeatable summaries without rewriting scripts. |
| Founder / operations lead | When comparing products or periods, generate a concise evidence report for a decision discussion. |

## Scope and acceptance criteria

| ID | Requirement | Acceptance criterion | Evidence/status |
|---|---|---|---|
| R1 | Ingest CSV/XLSX | Reject unreadable, empty or oversized input; preview valid data | CSV demonstrated; XLSX implemented, separate live test pending |
| R2 | Inspect and clean | Show missing values and exact duplicates; optional exclusion does not overwrite input | Offline checks passed; interactive cleaning test pending |
| R3 | Local analytics | Calculate totals, grouped difference and weighted margin; no Gemini calls | 17-check suite includes synthetic benchmark |
| R4 | Autonomous analysis | Model selects allowlisted tools, observes results and produces grounded answer within 5 model calls / 10 tool executions | Sample completed; broader live benchmark pending |
| R5 | Visual evidence | Chart uses tool-returned values; group truncation disclosed | Sample and larger CSV charts demonstrated |
| R6 | Failure recovery | Incomplete synthesis labeled, evidence retained, no fabricated report if evidence absent | Live 429 observed; simulated recovery checks passed |
| R7 | Session context | Retain up to five results; no cross-dataset or cross-mode history; opt-in follow-up context | Implemented; offline simulated context check passed |
| R8 | Export | Download Markdown report and JSON evidence | Markdown demonstrated; JSON implemented |
| R9 | Privacy | Require consent before AI requests; no key committed; disclose hosted data processing | UI and code implement disclosure; no formal security audit |

## User journey
Select mode → upload or choose sample → inspect quality → optionally exclude duplicates → ask a question or choose columns → execute → review report, charts and evidence → export or revisit session result.

## Proposed success metrics
North Star: proportion of analytical tasks ending in a user-accepted, evidence-backed answer within a defined time and call budget. Numerator: tasks meeting all conditions; denominator: all initiated eligible tasks. Track by mode, dataset type and question complexity. No baseline user data is available.

Guardrails: numerical claim agreement with reference calculations, task completion, correct tool selection, chart relevance, P95 latency, calls per task, API error rate, unsupported claims and privacy incidents. Offline tests alone cannot establish these metrics for live use.

## Non-goals
Unrestricted code execution, write access to databases, persistent chat memory, production multi-tenancy, automatic forecasts, causal claims and full financial accounting.

## Release / rollback
Release locally first. Reproduce offline checks; smoke-test local sample and CSV on hosting. Enable AI for a controlled audience only after quota and secret checks. If startup, numerical regression or sensitive-data exposure is observed, disable AI access or revert the release; retain local mode where safe. Broader rollout requires a live evaluation suite and abuse controls.
