# Market Requirements Document: PolicyDesk

> Status: Draft baseline. **0 staff interviews have been recorded yet (`Measured`).** All numeric targets and thresholds below are marked **`[Assumed]`** until replaced with real interview and pilot measurements.

## 1. Problem & Current Workarounds
Employees waste time digging through scattered policy documents or pinging HR, IT, and Finance for routine rules (such as travel limits, vendor payments, or leave policies). Replies arrive slowly and can vary depending on who answers. Support agents repeatedly answer the same policy questions instead of handling real exceptions, and administrators lack a clear trail of who asked what, who accessed restricted policies, and what changed.

## 2. Target Users
| User | Primary Goal | Current Pain / Workaround |
| --- | --- | --- |
| **Employee** (Primary) | Get a fast, trustworthy answer with an exact document & section citation, or raise a ticket when no rule covers their case | Searches multiple folders/files manually or messages colleagues `[Assumed]` |
| **Support Agent** | Spend less time on repeat policy questions and receive well-routed tickets | Answers the same basic questions daily and manually re-routes unclear tickets `[Assumed]` |
| **Administrator** | Enforce department access rules, control AI spending, and keep a verifiable audit trail | No unified visibility into questions, access boundaries, cost, or policy changes `[Assumed]` |

## 3. Product Intent
Give staff one place to ask policy questions and receive short, cited answers strictly from documents they are authorized to read—and let them draft and confirm a helpdesk ticket when no policy answers their question.

## 4. Alternatives (Including Doing Nothing)
| Option | Strengths | Weaknesses |
| --- | --- | --- |
| **Do nothing** | Zero build or running cost (`$0` `[Assumed]`) | Slow answers, inconsistent guidance, and repeat support load continue |
| **Static FAQ / better folder search** | Low cost (`[Assumed]`), predictable behavior | Users still read whole documents and access boundaries are hard to enforce per snippet |
| **Buy an off-the-shelf SaaS assistant** | Fast initial rollout | Recurring seat cost (`[Assumed]`), external data hosting, vendor lock-in |
| **Build PolicyDesk** | Enforces tenant & department permissions before retrieval, keeps audit/cost controls | Requires engineering setup, evaluation maintenance, and model operating cost (`[Assumed]`) |

## 5. Success Measures (Pilot Targets)
- **Measured baseline:** `0` staff interviews completed so far (`[Measured]`); baseline repeat-ticket rate and search time are not yet recorded (`[Measured: unknown]`).
- **Pilot citation accuracy:** At least **60%** of pilot questions answered with a valid, correct citation (`[Assumed]`).
- **Helpdesk deflection:** At least **30%** fewer repeat policy questions to the helpdesk after **1 month** of pilot use (`[Assumed]`).
- **Zero access leaks:** **0** answers or search snippets exposing a document the user is not allowed to read (`[Assumed]` non-negotiable target).

## 6. Stop Conditions (When We Pause or Kill the Project)
- **Poor answer quality:** Fewer than **40%** correct cited answers after **2** rounds of retrieval/prompt fixes (`[Assumed]`).
- **Unresolved access leak:** **1** or more cross-department or cross-tenant access leaks that cannot be reproduced, fixed, and covered by an automated test (`[Assumed]`).
- **Negative unit economics:** Monthly model + hosting cost exceeds the estimated value of staff and support time saved (`[Assumed]`).

## 7. Next Step: Staff Interviews (Target: 5 Staff Members `[Assumed]`)
Replace the `[Assumed]` items above with `[Measured]` notes after interviewing **5** staff members (`[Assumed]` sample size):
1. Tell me about the last time you looked for a company rule. What did you do first, and how many places did you check?
2. How long did it take, and how did you verify the answer was current and correct?
3. What would make you trust—or refuse to use—an automated policy answer?
