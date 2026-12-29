---
name: empirical-research
description: Researches new requests, features and ideas against a project's principles and goals, and checks the key assumptions with a small experiment, measurement or test before recommending anything. Ends with a recommendation to proceed, adapt, defer or reject, backed by evidence. Use when the user proposes a new feature, tool, dependency, design or process, asks whether something is worth doing, or when you are about to suggest a significant change yourself. Not needed for trivial edits or questions answered by a single direct lookup.
---

# Empirical research

Find out whether a new idea should go into the project, using the project's own criteria and real evidence. The skill is generic: the criteria live in each project's `PRINCIPLES.md` and `GOALS.md`. Research ends with a recommendation. It doesn't by itself authorize building, deploying or adopting the idea.

## When to use

- A user or an agent proposes a new feature, tool, dependency, integration, architecture or workflow.
- An idea relies on an assumption nobody has checked.
- Two approaches could both work and the choice is costly to reverse.
- Before starting work in a new or existing repo, to set up this research process along with the project's principles and goals.

## 1. Bootstrap the repo

1. **Look before writing.** Check for `PRINCIPLES.md` and `GOALS.md` at the root. Read existing `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, `README.md` and research docs. Reuse equivalent documents and never overwrite existing instructions.
2. **Set up missing criteria** with `design-principles` and `project-goals`, in a new or an existing repo. If those skills aren't installed, ask the owner for the missing decision rules and success measures, and record the confirmed answers in those two files.
3. **Learn how the project can be tested.** Find the existing test commands, benchmarks, local environments and ways to collect measurements. Note which ones write data or cost money.
4. **Install the skills in the repo**, in the folder its agents read (`.cursor/skills/`, `.claude/skills/` or `.agents/skills/`), so cloud agents get them with the clone. If the project needs adaptations, edit its copy and leave the shared source unchanged.
5. **Add an always-on instruction.** Cloud agents reliably read only the rules inside the repo. If root `AGENTS.md` already has a `## Project decision rules` section, make sure it requires empirical research. Otherwise append:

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
6. **Check the setup** with one small, safe experiment or existing test, and confirm every linked file exists.

If the current task is read-only planning, propose these changes in the chat instead of writing them.

## 2. Interview the owner

Early on, ask what is needed to research ideas in this project without asking each time. Combine these with the principles and goals interview when possible. Ask at most five questions per round, offer two to four options or a proposed answer with its impact, and recommend one.

1. Which kinds of requests or changes should always be researched first?
2. Where may experiments run, and what limits apply to time, cost and data?
3. What evidence would convince you: a test, a benchmark, a prototype, a trial with users?
4. Which research decisions can agents make alone, and which recommendations always need your approval?

Show a short summary, ask the owner to confirm it, and **end your turn**. Save confirmed answers in `PRINCIPLES.md`, `GOALS.md` or the project's adapted copy of this skill. If nobody can answer, mark proposals as unconfirmed.

For an individual idea, read first. Ask only if the underlying problem, the user need or an essential constraint is still unclear.

## 3. Research and recommend

1. **State the problem.** Write down who has it, what outcome they need and why now. Describe two to four alternatives, including doing nothing and the smallest change that could solve it. Check whether the project already solves part of it.
2. **Check against principles and goals.** If either file is missing, say so and use documented project rules, marking the gap. For every relevant principle and goal, record **supports**, **conflicts**, **no effect** or **unknown**, with the ID and a reason. Check guardrails, affected subsystems and non-goals too. A breached hard constraint rules out the option unless the owner decides to change that constraint. If every version of the idea breaches one, recommend rejecting or reworking it, and skip experiments that would breach it themselves.
3. **Name the assumptions.** List the claims the decision depends on, and pick the riskiest one that a cheap test can settle.
4. **Define the experiment before running it.** Write the hypothesis, the baseline (usually the current state), the measurement, the time limit and the result that would support or refute it. Take thresholds from the goals where possible.
5. **Run a small experiment, measurement or test.** Use a test, a throwaway prototype, a benchmark or a limited trial with representative conditions. Keep it local or isolated, and check that commands don't write to production or shared data. Don't spend money, send messages or expose private data without approval. Compare alternatives under the same conditions, and repeat noisy measurements.
6. **Evaluate the result.** Separate what you observed from what you inferred. Note sample size, environment and limitations. Documentation and other people's reports help form hypotheses but don't replace a check. If a result is surprising, check the measurement itself.
7. **Recommend.** Choose one: **proceed**, **proceed with changes**, **defer** or **reject**. Don't recommend proceeding on an untested key assumption. If a meaningful experiment can't be run, mark the recommendation **inconclusive** and say exactly what would settle it.

Keep the report short:

| Section | Content |
|---|---|
| Recommendation | The verdict and its main reason, in two or three lines |
| Fit | Relevant principles and goals, by ID, marked supports, conflicts or unknown |
| Evidence | The experiment, baseline, result and how to reproduce it |
| Alternatives | The options considered and why they lost |
| Open points | Risks, limitations and anything not tested |
| Next step | The smallest useful action, and whether it needs approval |

Deliver the report in the chat. Save it in the repo, for example under `docs/research/`, only if the user or the project's rules ask for it. Remove throwaway files you created.

## 4. Use research to decide autonomously

When the evidence is clear and the result fits confirmed principles and goals, recommend the best option without asking the owner to choose. If the current task already authorizes implementation and the evidence supports one option, use that option within your authority and include the evidence.

Ask the owner only when the idea conflicts with a confirmed principle or goal, fits no recorded goal, requires a decision outside your authority, or the evidence remains inconclusive and the decision can't wait. Give options and a recommendation.

## 5. Evaluate and refine

After an adopted idea ships, measure the actual outcome and compare it with the experiment. Record misses and what would have detected them earlier.

Keep three to five past research cases with known outcomes, for example in `docs/decision-evals.md`. Periodically, and after changing this process, rerun a few from the original request without showing the outcome. Check whether the research found the critical assumption, tested it fairly and reached the right verdict. Track inconclusive reports, reversed recommendations and adopted changes that failed to improve their goals.

If research repeatedly hits the same missing rule or metric, propose an addition to `PRINCIPLES.md` or `GOALS.md` for the owner to confirm. Keep the owner closely involved at first and reduce check-ins as the results consistently match their judgment. Turn recurring checks into automated tests when useful. Keep personal data and secrets out of saved findings.

## Language

Talk to the user in the language they write in. Keep code, paths, commands and IDs as they are.
