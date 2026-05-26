---
name: gap-analysis-facilitator
description: Facilitates a structured ten-step gap-analysis procedure to validate whether a proposed AI agent skill addresses a real recurring agent failure or a vanity capability. Use when starting a new skill, auditing an existing skill inventory for coverage holes, or evaluating a build-this-skill proposal. Don't use for trivial pattern wrappers, security-mandated skills with no discretion, or proposals that duplicate an existing entry in skills/INDEX.md.
license: MIT
allowed-tools: Read Glob Grep
metadata:
  version: "0.1.0"
  status: experimental
  lifecycle_phase: create
  category: core
  last_tested: 2026-05-26
  eval_score: "0.00"
  security_status: pending-initial-review
  owners: henrik
  cost_profile: low
  primary_sources:
    - "https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills"
    - "https://www.anthropic.com/engineering/writing-tools-for-agents"
    - "https://www.producttalk.org/opportunity-solution-trees/"
    - "https://www.svpg.com/assessing-product-opportunities/"
    - "https://agentskills.io/specification"
---

# Gap Analysis Facilitation Procedure

Conduct a structured ten-step facilitation to validate whether a proposed agent skill addresses a real, recurring agent failure. Produce a Markdown deliverable that gates the Create phase of the skill lifecycle.

This procedure exists because the dominant failure mode in solo AI engineering is premature solutioning. Anthropic's guidance is explicit: "Identify specific gaps in your agents' capabilities by running them on representative tasks and observing where they struggle."

## Step 1: Validate the Desired Outcome

1.  Capture the operator's proposed skill name and intended capability.
2.  Reformulate the goal as a measurable agent behavior in the form: "Agent completes <workflow X> without human correction in <Y%> of runs."
3.  If the outcome remains vague after one reformulation attempt, halt the procedure and request a measurable target. Do not advance to Step 2.

## Step 2: Enumerate Recurring Workflows

1.  List the top five to ten task types the agent encounters repeatedly.
2.  Quantify each row with frequency (occurrences per week) and current pain level (0–5).
3.  Discard rows with frequency below one per week unless the row is high-stakes (security, compliance, audit). Document discarded rows in the deliverable for traceability.

## Step 3: Collect Concrete Failure Evidence

1.  For each candidate workflow surviving Step 2, request transcript excerpts, prompts that triggered failure, and downstream rework cost.
2.  Reject any candidate without at least one concrete failure transcript. Mark such candidates as "hypothetical" in the deliverable and halt advancement for them.

## Step 4: Classify the Current Failure Mode

Categorize the agent's existing behavior in the failure case as exactly one of:

1.  Hallucinates a plausible-but-wrong answer.
2.  Offloads the work back to the human operator.
3.  Skips the step silently.
4.  Uses a suboptimal workaround.
5.  Refuses to attempt.

The selected category determines the corrective approach. Hallucination requires procedural knowledge. Offload requires a workflow definition. Workaround requires a reference or tool upgrade.

## Step 5: Distinguish Knowledge Gap from Tool Gap

Apply Anthropic's distinction:

*   **Procedural knowledge gap** — the agent lacks "how the world works" understanding. Encode in the new skill's SKILL.md body.
*   **Tool gap** — the agent lacks connectivity to an external system, file format, or API. Encode as scripts in the skill or as an MCP server.

If unclear, write down what an expert human would do. Steps shaped as "open URL, run command, parse output" indicate a tool gap. Steps shaped as "interpret X, decide Y, frame Z" indicate a knowledge gap.

## Step 6: Inventory Existing Alternatives

1.  Read `skills/INDEX.md` and grep for semantically related skill descriptions. Anthropic warns: "Too many tools or overlapping tools can also distract agents."
2.  Inspect the external registries listed in `references/external-registries.md`.
3.  Tabulate each alternative with coverage percentage and reason it is insufficient.
4.  If any alternative achieves above eighty percent coverage, change the recommendation to "Extend existing skill" rather than "Author new skill."

## Step 7: Quantify Frequency

1.  Count gap occurrences in the last thirty days from agent logs or session history.
2.  Estimate occurrences in the next thirty days.
3.  Tag the trend as increasing, stable, or decreasing.
4.  If frequency is below one per quarter, change the recommendation to "Document as known limitation" unless Step 2 marked the workflow as high-stakes.

## Step 8: Quantify Unmitigated Cost

Compute, per occurrence:

1.  Engineer correction time in minutes.
2.  Count of downstream errors introduced.
3.  User-facing impact severity.

Multiply by Step 7's frequency to produce a per-month cost figure. This figure drives prioritization in Step 11.

## Step 9: Identify Beneficiaries

1.  Name the custom agent (Orchestrator, DevSecOps Specialist, AI Security Specialist, Platform Architect) that will trigger this skill.
2.  Mark the skill as general-purpose or single-agent.
3.  If single-agent, set the deliverable's recommended `category` to `integrations` rather than `core`.

## Step 10: Define the Validation Criterion

State a verifiable test in the form: "If skill X is authored and workflow Y is re-run, failure rate drops from A% to B%." This criterion gates entry into the Test phase of the skill lifecycle.

## Step 11: Produce the Deliverable

1.  Read `assets/deliverable-template.md` as the scaffold for the gap-analysis output.
2.  Populate every section from the data collected in Steps 1–10.
3.  Write the file to `skills/<category>/<proposed-skill-name>/discover/gap-analysis-YYYY-MM-DD.md`.
4.  Set the deliverable's `Status` field to `validated` only when every step passed without halt. Otherwise set it to `draft` or `rejected` with reasoning.

## Anti-Patterns to Reject During Facilitation

1.  **Premature solutioning** — Operator names a feature before naming a failure. Return to Step 3.
2.  **Feature wishlist** — Operator wants a "GitHub skill" or "Slack skill" without a recurrent agent failure. Return to Step 1.
3.  **One-off urgency** — Operator wants a skill for a single recent incident. Apply Step 7. Frequency of one means runbook, not skill.
4.  **Vanity capability** — Operator wants the skill because a competitor or vendor announced one. Re-run Steps 1, 3, and 9.
5.  **Overlapping description** — Proposed skill description is semantically close to an existing entry. Force side-by-side comparison.
6.  **Wrapper skill** — Proposed body is "thin wrapper around X with a few preferences." Reject unless durable procedural knowledge is present.

## Error Handling

*   **Missing evidence (Step 3):** Halt the procedure. Do not synthesize hypothetical failures. Instruct the operator to run the failing workflow and collect transcripts before resuming.
*   **Vague outcome (Step 1):** Halt and request a measurable target. Do not proceed with implicit goals.
*   **Frequency below threshold (Step 7):** Switch recommendation to "Document as known limitation" and write a runbook reference into the deliverable.
*   **Validation script not run (lifecycle gate):** Execute `python3 tools/validate-skill-metadata.py --name "<name>" --description "<description>"` from the repository root before the deliverable can move past `draft`.

## References

*   Source citations grounding this procedure: `references/sources.md`
*   External skill registries to inspect during Step 6: `references/external-registries.md`
*   Output deliverable scaffold: `assets/deliverable-template.md`
