---
name: tweetclaw-x-source-evidence
description: |
  Collects reviewable X/Twitter source evidence with TweetClaw before downstream analysis or reporting. Use when an operator needs public tweet, reply, follower, user, media, monitor, webhook, or giveaway evidence for an agent workflow. Don't use for drafting, posting, replying, sending direct messages, uploading media, scheduling, or account-control actions.
license: MIT
compatibility: |
  Requires OpenClaw or npm access to @xquik/tweetclaw. Network access: yes. External tools: openclaw, node or npm.
allowed-tools: Read Grep Bash
metadata:
  version: "0.1.0"
  status: experimental
  lifecycle_phase: create
  category: integrations
  last_tested: 2026-06-16
  eval_score: "0.00"
  security_status: pending-initial-review
  owners: kriptoburak
  cost_profile: low
  dependencies: []
  primary_sources:
    - "https://github.com/Xquik-dev/tweetclaw"
    - "https://registry.npmjs.org/@xquik%2ftweetclaw"
    - "https://docs.openclaw.ai/cli/plugins"
---

# TweetClaw X Source Evidence Procedure

Collect traceable public X/Twitter evidence with TweetClaw, then hand the normalized evidence packet to a separate analysis, reporting, or approval workflow.

## Step 1: Confirm Evidence Scope

1.  Capture the operator's target entity, handle, keyword set, URL list, time window, and final downstream workflow.
2.  Classify the requested evidence as tweet search, reply search, follower export, user lookup, media reference, monitor snapshot, webhook event, or giveaway draw record.
3.  Halt if the request includes drafting, posting, replying, sending direct messages, uploading media, scheduling, or account-control changes. Route those actions to a separate explicit approval workflow.

## Step 2: Verify TweetClaw Availability

1.  Prefer an existing OpenClaw plugin install when the runtime already exposes TweetClaw tools.
2.  If the plugin is absent, record the installation candidate as `npm:@xquik/tweetclaw` and require operator approval before install or update.
3.  Halt if no approved TweetClaw install, npm package, or OpenClaw plugin path is available.

## Step 3: Build the Query Plan

1.  List each query, handle, URL, or monitor rule as a separate collection unit.
2.  Assign one evidence purpose to each unit: source citation, competitor mention, support context, media reference, audience sample, event trigger, or giveaway audit.
3.  Set a deterministic dedupe key for each unit: public URL, post ID, user ID, media URL, webhook event ID, or normalized text hash when IDs are unavailable.

## Step 4: Collect Read-Only Evidence

1.  Run only read-only TweetClaw capabilities for the approved collection units.
2.  Capture source locator, collection timestamp, query, entity, author handle when policy allows, short excerpt, public metrics, media flags, and confidence label.
3.  Exclude private content, deleted content, locked-account content, raw credentials, cookies, access tokens, and session material from every evidence packet.

## Step 5: Normalize and Gate the Packet

1.  Deduplicate records by the selected key before any downstream scoring or writing workflow consumes the packet.
2.  Mark sampling gaps caused by time windows, unavailable public locators, access policy, rate limits, or partial exports.
3.  Deliver the final packet with record counts, excluded-record reasons, and source links. Keep interpretation, scoring, drafting, and publishing decisions outside this skill.

## Anti-Patterns to Reject

1.  **Thin automation handoff** - Reject requests that skip evidence scope and jump directly to posting or replying. Require Step 1 classification first.
2.  **Unapproved installation** - Reject automatic plugin installs or package updates. Require explicit operator approval for Step 2.
3.  **Raw timeline dump** - Reject unbounded timeline exports. Require query units, time windows, and dedupe keys.
4.  **Credential capture** - Reject packets containing cookies, API keys, tokens, session material, or account configuration.
5.  **Invented coverage** - Reject missing metrics presented as estimates. Lower confidence and record the sampling gap instead.

## Error Handling

*   **TweetClaw unavailable:** Record the missing install path and stop before collection.
*   **Query too broad:** Split the query into bounded collection units with explicit limits.
*   **Evidence lacks locators:** Keep the record only when a deterministic dedupe key and confidence reason exist.
*   **Write action requested:** Stop the evidence workflow and route to an approval-gated account action workflow.

## References

*   TweetClaw repository: `https://github.com/Xquik-dev/tweetclaw`
*   TweetClaw npm package metadata: `https://registry.npmjs.org/@xquik%2ftweetclaw`
*   OpenClaw plugin installation: `https://docs.openclaw.ai/cli/plugins`
