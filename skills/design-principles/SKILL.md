---
name: design-principles
description: Creates, maintains and applies a project's durable decision principles, stored in PRINCIPLES.md with always-on agent instructions pointing to them. Interviews the project owner early, then uses the confirmed principles to choose between options and resolve trade-offs without asking again. Use before starting work in a new or existing repo, when the project has no written principles, when choosing between designs, tools or approaches, or when the owner corrects an agent's decision. Works for software and other kinds of projects.
---

# Design principles

Give agents durable rules for deciding as the project owner would. The skill is generic: each project keeps its own principles in `PRINCIPLES.md` at the repo root. Principles say how to choose; `GOALS.md` (see `project-goals`) says what success looks like; `empirical-research` tests new ideas against both.

## When to use

- Before starting work in a new repo, or in an existing repo that doesn't have these files yet. Add them then and adapt them to the project if needed.
- Before a non-trivial decision that has more than one reasonable option.
- When reviewing a plan or a change, or when the owner corrects a decision.

For a trivial or mechanical edit, follow the existing repo conventions.

## 1. Bootstrap the repo

1. **Look before writing.** Check whether `PRINCIPLES.md` exists. In an existing repo, also read `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, `README.md`, `CONTRIBUTING.md` and any design or decision docs. If an equivalent document exists, reuse it and point to it. Never overwrite or delete existing instructions.
2. **Gather candidates.** In a new project, start from what the owner describes. In an existing one, look through recent changes, review comments and recorded decisions for repeated choices and corrections. Existing work shows what was done, not necessarily what the owner wants.
3. **Interview the owner** (next section) and write the confirmed result.
4. **Install the skills in the repo**, in the folder its agents read (`.cursor/skills/`, `.claude/skills/` or `.agents/skills/`), so cloud agents get them with the clone. If the project needs adaptations, edit its copy and leave the shared source unchanged.
5. **Add an always-on instruction.** Cloud agents reliably read only the rules inside the repo. Append this block to root `AGENTS.md`, creating the file if needed:

   ```markdown
   ## Project decision rules

   At the start of every non-trivial task, read PRINCIPLES.md and GOALS.md at the repo root. Use them to decide, and cite the relevant IDs when the choice matters. Research new features and significant changes before recommending them, and check the claims with a small experiment, measurement or test. Ask the owner only when a decision is uncovered or conflicting, or needs their approval.
   ```

   Adjust the block to the files that exist. If the repo uses Cursor rules, add the same text to `.cursor/rules/project-decisions.mdc` with this frontmatter, or rely on `AGENTS.md` when every agent in use reads it:

   ```markdown
   ---
   description: Always apply the project's principles and goals
   alwaysApply: true
   ---
   ```

   If another instruction file, such as `CLAUDE.md`, is read instead, make it point to `AGENTS.md`. Include the installed skills' paths if agents won't discover them on their own. Keep one copy of each rule.
6. **Verify the setup.** Check that every linked file exists and that the new instructions don't contradict existing ones.

In a monorepo, a subsystem may add its own principles. It can narrow the root principles but can't relax a hard constraint. If the current task is read-only planning, propose these changes in the chat instead of writing them.

## 2. Interview the owner

Ask early and in short rounds: at most five questions per round, the most important first. Don't ask what the repo already answers. Show a proposed answer or two to four options, say how each changes future decisions, and recommend one. Start with these and skip whatever is already clear:

1. Who is this project for, and what must it never do to them or their data?
2. When two good options conflict, which wins? For example: simplicity or flexibility, speed of delivery or maintenance, cost or quality.
3. What past decisions do you still stand behind, and which ones do you regret?
4. Which actions can an agent take alone, and which always need your approval?
5. In an existing project: which of the candidates I found are actually yours?

Group questions with any open questions about goals so the owner answers one message. Show the draft, ask the owner to confirm it, and **end your turn**. If nobody can answer, as in an unattended run, mark the proposals as unconfirmed and don't treat them as binding.

```markdown
# Principles

## Hard constraints
- **P1:** <rule that always applies>. Why: <reason>. Checked by: <test, check or manual review>.

## Decision principles
- **P2:** Prefer <A> over <B> when <situation>. Why: <reason>.
  - Example: <a past or realistic choice made with this rule>.

## Trade-offs
- When P2 and P3 conflict, <which one wins, and in which case>.

## Agent authority
- Agents decide alone: <kinds of decisions>.
- Ask the owner first: <actions and decisions>.

## Unconfirmed
- <proposal, or remove this section>
```

Aim for roughly five to twelve principles. Make each one specific enough that two agents would choose the same option. Drop platitudes that never rule anything out, and merge duplicates. Keep IDs stable and don't reuse retired ones. Keep personal data and secrets out of the file.

## 3. Use the principles to decide

1. Read `PRINCIPLES.md` and `GOALS.md`. If either is missing, propose setting it up; don't invent rules to fill the gap.
2. List the realistic options, including doing nothing.
3. Eliminate every option that breaks a hard constraint. No other benefit offsets a broken hard constraint.
4. Choose among the rest using the decision principles, the recorded trade-offs and the goals. For a new idea or a claim that can be tested, get empirical evidence before committing.
5. Proceed with the chosen option if it is within your authority, and cite the principles briefly.

Ask the owner only when no confirmed principle covers a meaningful decision, when two principles conflict and no recorded trade-off resolves it, or when the action needs approval. Bring options and a recommendation, and continue with whatever doesn't depend on the answer.

## 4. Evaluate and refine

Keep the owner closely involved at first. When they correct you, note what the written rule missed and propose a reworded or new principle. Don't turn a one-off exception into a general rule.

Collect three to eight past or realistic decisions where the owner has said what they would choose. Keep them in the repo, for example in `docs/decision-evals.md`. For each case, give an agent only the situation and the current files, hide the known answer, and compare its choice with the owner's.

Rerun these cases after setup, after each substantial edit and periodically during normal work. Track how often the agent matches the owner, how many avoidable questions it asks and how often the owner reverses it. If a case fails, fix the wording or add the missing rule, then rerun all cases to catch contradictions.

Turn repeated corrections into a lint rule, test or structural check when possible. Merge, clarify or retire principles that are duplicated, stale or no longer followed. Get the owner's approval before changing their confirmed principles. Reduce check-ins as the agent's decisions consistently match theirs.

## Language

Talk to the user in the language they write in. Keep code, paths, commands and IDs as they are.
