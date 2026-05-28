# Gap Analysis: <proposed skill name>

**Date:** YYYY-MM-DD
**Facilitator:** gap-analysis-facilitator v0.1.0
**Status:** draft | validated | rejected

## Step 1 — Desired outcome

<Measurable target: "Agent completes <workflow X> without human correction in <Y%> of runs.">

## Step 2 — Recurring workflows considered

| Workflow | Frequency (per week) | Pain (0–5) | Carried forward? |
|----------|----------------------|------------|------------------|
| ...      |                      |            |                  |

## Step 3 — Concrete failure evidence

<Transcript excerpts, prompts that triggered failure, downstream cost. If marked "hypothetical" anywhere, the gap is unvalidated.>

## Step 4 — Current failure mode

- [ ] Hallucinates plausible-but-wrong answer
- [ ] Offloads work back to operator
- [ ] Skips silently
- [ ] Uses suboptimal workaround
- [ ] Refuses to attempt

## Step 5 — Gap classification

- [ ] Procedural knowledge
- [ ] Missing tools
- [ ] Both

<Reasoning>

## Step 6 — Inventory of existing alternatives

| Existing alternative | Coverage of gap | Why insufficient |
|---|---|---|
| ... |  |  |

## Step 7 — Frequency and trend

- Occurrences in last 30 days: ...
- Estimated occurrences in next 30 days: ...
- Trend: increasing | stable | decreasing

## Step 8 — Unmitigated cost

- Engineer correction time per occurrence: ... minutes
- Downstream errors per occurrence: ...
- User-facing severity: ...
- Computed monthly cost: ...

## Step 9 — Beneficiaries

- Triggering agent(s): ...
- General-purpose or single-agent: ...
- Recommended `category`: core | tools | prompts | integrations

## Step 10 — Validation criterion

<"If skill X is authored and workflow Y is re-run, failure rate drops from A% to B%.">

## Step 11 — Recommendation

- [ ] Author new skill (proceed to Create phase)
- [ ] Extend existing skill: <name>
- [ ] Document as known limitation; revisit in N weeks
- [ ] Reject — gap insufficient

## Linked Decision Record

<governance/records/decisions/ADR-XXX-<slug>.md if the recommendation triggers an ADR.>
