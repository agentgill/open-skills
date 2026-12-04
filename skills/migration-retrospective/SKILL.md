---
name: migration-retrospective
description: Build the retrospective of an AI-assisted migration project - timeline by phase, results, session time, token usage and estimated API cost - for stakeholders. Use when asked for a retrospective, project timeline, effort or token or cost estimate, or lessons learned of a migration.
---

# Retrospective

Goal: one page a stakeholder can read: what happened when, what it delivered, what it took.

## Sources

| What | From |
|---|---|
| Phases, dates, results | The Record section of `AGENTS.md`, and `git log` (commits per day) |
| Session time and tokens | The agent's local session logs: `python3 scripts/session_usage.py <log folder>` |
| Prices | The provider's current pricing page. Look them up; do not use remembered prices. |

`scripts/session_usage.py` prints counts only: per day, per model, and totals. For Claude Code the log folder is `~/.claude/projects/<project folder name>/`.

## Steps

1. **Phases.** Group the dated record into 5 to 8 phases (for example foundations, full extract and scope, loaders proven in test, UAT, production cutover, post-live, follow-up loads). For each: dates and one result line with counts.
2. **Usage per phase.** Sum the script's daily figures over each phase's dates.
3. **Cost.** Per model: output tokens, cache writes, cache reads and uncached input, each at its own price. Give one total and the split.
4. **Draw the timeline:** one row per phase: when, phase, result, session time, tokens. Totals at the bottom. Write a file the user can open and edit, and tell them where it is.
5. **Lessons.** From the record: what was found late, what was redone, which prerequisite differed between environments, which decisions blocked progress. Three to seven, each with its effect.

## Say how to read the numbers

- **Coverage:** days with commits but no session log make the totals a lower bound. Name the days.
- **Session time** is the time between consecutive messages, with long gaps capped (5 minutes). It is not total human effort: meetings and business review are outside it.
- **Tokens:** most are context re-read from cache, at a much lower price than output. State the output tokens separately.
- **Cost** is list price for pay-as-you-go API use. A subscription is billed differently.
- **A phase boundary** that falls inside a day puts that day's usage in one phase. Say which.

## Content rules

Counts only. No names of data subjects, no record content, no environment ids, no credentials. Ask before naming the client or people in a document for wider sharing.
