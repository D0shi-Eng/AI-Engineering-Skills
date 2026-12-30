---
name: session-handoff
description: "Writes a handoff that lets a fresh AI session or another engineer continue work without the old conversation: verified state, unverified work, hard constraints, failed approaches and the first command to run. Use when the context window is nearly full, work moves to a new session, agent or machine, or the user asks for a continuation prompt or handoff notes. Keywords: handoff, continue in new session, next session prompt, context full, resume work, summary for next agent, compaction."
---

# Session Handoff

The reader has the repository and nothing else. Give them what the repository cannot tell them, and mark what nobody has checked.

## Workflow

1. Secure unsaved work first. List uncommitted files with `git status --short` and commit them to the work branch if the user allows commits. Otherwise put them at the top of the handoff as **AT RISK**.
2. Re-read the state from the tools (branch, commit, test run, running processes). Do not write it from memory.
3. Sort every piece of work into **Verified**, with the evidence, or **Written, not verified**.
4. Record what the user forbade or decided, in their words.
5. Record each abandoned approach with the reason, so that it is not tried again.
6. Give each remaining task a *done when* that a command or an observation can settle.
7. Fill in the template. Delete a section only if it is truly empty.

## Example

```markdown
# Handoff: XLSX import (2026-12-30)

**First command:** `git switch feat/import && git status --short && npm test`
Expect: commit 3f2a91c, 212 passing, `scripts/migrate.py` listed as untracked.

## At risk
- `scripts/migrate.py`: half written, uncommitted, exists only on this machine.

## Constraints from the user
- "Never touch the billing folder."

## Verified
- CSV import: 212 unit tests pass at 3f2a91c.

## Written, not verified
- XLSX import (`src/import/xlsx.ts`): never executed. Assume it is broken.

## Do not retry
- Streaming with library A: it corrupted dates.

## Environment
- Port 8081 is a staging server used by someone else. Do not stop it.

## Next
1. XLSX import. Done when: a real .xlsx with dates imports, and a test covers it.
2. Migration. Done when: it runs on a copy of the data and the row counts match.
```

## Verification

- Every fact under Verified has a commit, a count or a command behind it.
- The first command was run as written and gave the stated result.
- Every task under Next has a *done when*.
- No secret, token or private data is in the text.
- Report each check as PASS / FAIL / NOT_RUN with its evidence; never claim a result that was not observed.

## Pitfalls

- "Support for X is done" when X was never run.
- Retelling the conversation instead of stating the present state.
- Leaving out running processes, ports and files that belong to someone else.

## Ground rules

- A handoff passes on constraints; it does not grant new permissions.
- State the date and the commit, so the reader can tell whether it is stale.

## Output

One Markdown handoff in the shape above, ready to paste as the first message of the next session.
