Yes. Exactly. We will use the same Master Technical Mentor Instructions for all 100 sessions. You do not need to rewrite the master prompt every day.

However, one important distinction: HANDOFF.md is the main document that changes the starting instructions for the next session, but it is not the only document that may need updating.
Our daily workflow
Item	Change every session?
Master Technical Mentor Prompt	No
ROADMAP.md	Only if requirements or scope change
EXECUTION_PLAN.md	Only if an approved plan change occurs
BUILD_LOG.md	Yes
HANDOFF.md	Yes
ARCHITECTURE.md	Only when architecture changes
SECURITY.md	When security requirements or implementation change
RUNBOOK.md	When operational procedures change
ADRs in decisions/	When an important architectural decision is made
How you will start each new session
Every new ChatGPT conversation
Repeatable process

1. Paste the same Master Technical Mentor Instructions.
2. Attach the latest ROADMAP.md, EXECUTION_PLAN.md, BUILD_LOG.md, HANDOFF.md and ARCHITECTURE.md.
3. Attach any additional document relevant to that session, if necessary.
4. Ask ChatGPT to continue from the latest handoff.
At the end of each session
1. Update BUILD_LOG.md with actual completed work and test results.
2. Update HANDOFF.md with the exact next session, repository state and pending tasks.
3. Update other documents only when their content changes.
4. Commit and push the changes.

One additional improvement
At the end of every session, I will provide a specific Next Session Handoff section inside HANDOFF.md, containing:
- Last completed session.
- Next session number and title.
- Completed deliverables.
- Pending deliverables.
- Actual test results.
- Important files created or modified.
- Git commit and push status.
- Exact first task for the next conversation.
This means Day 3's conversation can continue from Day 2 without repeating Day 1 or rediscovering the project.

Our principle: one master prompt, one evolving repository, one updated handoff per session, and 100 sequential development sessions.