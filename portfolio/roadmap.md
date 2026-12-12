# Product roadmap

Priorities are proposed product judgments, not validated customer demand. No additional features are claimed as shipped.

| Priority | Opportunity | Rationale | Proposed acceptance criteria |
|---|---|---|---|
| P0 | Hosted release smoke tests | Existing live URL must serve the updated app | Local sample and CSV run; requirements install; secrets not exposed |
| P0 | Live agent benchmark | Offline tests do not measure reasoning | 30+ varied questions; report task completion, numerical accuracy, tool choice, latency and failure rate |
| P0 | AI tool edge-case parity | Local and AI paths differ | Test non-finite values, missing groups, zero denominators and invalid schemas on both paths |
| P0 | Public AI abuse protection | Shared key can exhaust quota | Authentication or restricted access, request quotas, operational kill switch |
| P1 | Evidence-to-claim validation | Synthesis can overstate results | Check numerical claims against tool evidence; flag unsupported claims |
| P1 | Chart relevance and accessibility | Avoid misleading or redundant visuals | Evaluate chart intent, labels, units and group limits |
| P1 | Richer analytical tools | Current tool set limits complex questions | Validated filters, multi-column comparisons and robust statistics |
| P2 | Durable workspace history | Session-only context cannot persist | Explicit consent, retention and deletion controls |
| P2 | Read-only SQL integration | Broader data access | Restricted credentials, query validation, test and audit trails |

Proposed release targets for a future live benchmark: at least 95% numerical correctness and 90% task completion on a defined evaluation set; zero observed unsupported numerical claims or unauthorized actions. These are targets, not results. Monitor P95 latency, average model calls and quota failures separately. Pause rollout if critical numerical or security failures are observed.
