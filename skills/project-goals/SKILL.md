---
name: project-goals
description: Creates, maintains and applies measurable goals for a project and its subsystems, stored in GOALS.md with always-on agent instructions pointing to them. Interviews the project owner early to define outcomes, metrics, baselines, targets and non-goals, then uses them to prioritize work and judge results. Use before starting work in a new or existing repo, when the project has no measurable goals, when deciding what to work on or whether a change helped, or when reviewing progress. Works for software and other kinds of projects.
---

# Project goals

Define how to tell whether a project, and each of its parts, is succeeding. The skill is generic: each project keeps its own goals in `GOALS.md` at the repo root. Goals say what success looks like; `PRINCIPLES.md` (see `design-principles`) says how to choose; `empirical-research` tests new ideas against both.

## When to use

- Before starting work in a new repo, or in an existing repo that doesn't have these files yet. Add them then and adapt them to the project if needed.
- When prioritizing tasks, setting scope or choosing between approaches.
- Before and after a significant change, to check that it moved the project forward.
- When reviewing progress or redefining what the project should achieve.

## 1. Bootstrap the repo

1. **Look before writing.** Check for `GOALS.md`. In an existing repo, read `README.md`, `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, `PRINCIPLES.md`, roadmaps, tests, dashboards and recent issues. If an equivalent document exists, reuse it and point to it. Never overwrite or delete existing instructions.
2. **Gather candidates.** Identify who uses the project and which outcomes matter to them. List the main subsystems or work areas. Measure what you can already measure without changing the project.
3. **Interview the owner** (next section) and write the confirmed result.
4. **Install the skills in the repo**, in the folder its agents read (`.cursor/skills/`, `.claude/skills/` or `.agents/skills/`), so cloud agents get them with the clone. If the project needs adaptations, edit its copy and leave the shared source unchanged.
5. **Add an always-on instruction.** Cloud agents reliably read only the rules inside the repo. If root `AGENTS.md` already has a `## Project decision rules` section, make sure it points to `GOALS.md`. Otherwise append:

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
6. **Run each measurement once** to confirm it works, and check that every linked file exists.

If the current task is read-only planning, propose these changes in the chat instead of writing them.

## 2. Interview the owner

Ask early and in short rounds: at most five questions per round, the most important first. Offer proposed values or two to four options, give the impact of each and recommend one. Don't ask for numbers you can measure yourself.

1. What should be different for the people who use this, and when would you say the project is successful?
2. What can we observe or measure to know that, and what is the current value?
3. Which outcome matters most if two conflict?
4. What should each main subsystem contribute, and what must not get worse along the way?
5. What is deliberately out of scope, even if it would be useful?

Group questions with any open questions about principles so the owner answers one message. Show the draft, ask the owner to confirm it, and **end your turn**. If nobody can answer, mark the proposals as unconfirmed and don't use them to drop work or settle priorities.

```markdown
# Goals

## Overall
- **G1** (priority 1): <outcome for users or the project>
  - Metric: <what is measured, with unit>
  - Baseline: <value and date> | Target: <value> by <date or milestone>
  - How to measure: <command, query or repeatable procedure>

## Subsystems
- **G2** (<subsystem>, supports G1): <outcome>
  - Metric: ...
  - Baseline: ... | Target: ...
  - How to measure: ...

## Guardrails
- **G3**: <measure that must stay within a limit>. How to measure: ...

## Non-goals
- <what the project won't pursue for now>

## Evaluation cases
- <situation> -> <the choice the owner would make, with reason>
```

Keep two to five overall goals and one to three goals per important subsystem. Every subsystem goal should support an overall one. Measure outcomes, not output: lines written or tasks closed don't show success. If a baseline can't be measured yet, write `unknown` and how to obtain it; never invent a number. Where only a qualitative judgment is possible, define a repeatable rubric or a user observation task. Keep personal data and secrets out of the file.

## 3. Use the goals to decide

1. Read `GOALS.md` and `PRINCIPLES.md`. If goals are missing, propose setting them up; don't make up targets.
2. For each option, say which goals it should improve, which it could hurt and whether it falls under a non-goal. Include doing nothing.
3. Discard options that break a hard constraint, a guardrail or a confirmed non-goal. Don't optimize a subsystem metric at the expense of a higher-priority overall goal.
4. Choose the option expected to do most for the highest-priority goals for its cost and risk. When the effect is uncertain, test it before committing.
5. Proceed if the choice is within your authority, and verify the result by measuring the affected goals where practical.

Ask the owner only when work serves no recorded goal, when confirmed goals of similar priority conflict, or when someone asks to change a target or a non-goal. Present the options and your recommendation.

## 4. Evaluate and refine

Keep the owner closely involved at first. Measure the goals at the project's milestones or on a regular schedule, and report the dated values to the owner.

After setup and after each substantial change, evaluate the goals with at least a few past or realistic prioritization decisions. Give an agent the situation and the current files without the known answer, and compare its choice with the owner's. If the project keeps shared cases in `docs/decision-evals.md`, use that file instead of duplicating cases in `GOALS.md`. Also check:

- **Measurable:** another agent running the same procedure gets a comparable result.
- **Aligned:** subsystem goals still serve the overall goals, and no goal conflicts with `PRINCIPLES.md`.
- **Not gamed:** improving the metric also improves the outcome it stands for. If not, change the metric or add a guardrail.
- **Current:** achieved goals are closed or replaced, and stale ones are retired.

When the owner corrects a prioritization or a measurement gives a misleading result, propose a specific change and add the case to the evaluation. Keep IDs stable. Change confirmed targets, priorities or non-goals only with the owner's approval. Reduce check-ins as the agent's priorities consistently match theirs.

## Language

Talk to the user in the language they write in. Keep code, paths, commands and IDs as they are.
