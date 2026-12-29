# empirical-research

An agent skill that researches new requests, features and ideas against a project's principles and goals.

It checks the key assumptions with a small experiment, measurement or test before recommending anything, then ends with a verdict: proceed, adapt, defer or reject, backed by evidence.

## Why it exists

Agents like to recommend and build. A polished suggestion can look decided when the key claim was never checked. By then the project has adopted a tool, a design or a process on faith.

This skill makes research the default for significant changes. The criteria live in each project's `PRINCIPLES.md` and `GOALS.md`. Research ends with a recommendation; it does not by itself authorize building, deploying or adopting the idea.

## Install

For Claude Code, clone the repo and copy this folder into your skills folder:

```bash
git clone https://github.com/lbartroli/agent-skills.git
mkdir -p ~/.claude/skills
cp -r agent-skills/skills/empirical-research ~/.claude/skills/
```

Other agents that read `SKILL.md` files can use it too. Point them at this folder.

## Use

When someone proposes a new feature, tool or approach:

> Should we add Redis for session storage? Research it before we decide.

Or before you suggest a significant change yourself. It states the problem, checks principles and goals, runs a small safe experiment, and returns a short report with a recommendation.

## What's inside

| File | What it is |
|---|---|
| `SKILL.md` | The instructions the agent follows |

## Good to know

- Not needed for trivial edits or questions answered by a single direct lookup.
- Experiments stay local or isolated. Spending money, sending messages or exposing private data needs approval.
- A breached hard constraint rules an option out unless the owner changes that constraint.

## License

[MIT](LICENSE), by Lucas Bartroli. If you copy, modify or redistribute the skill, keep the copyright and license notice.

The research findings you produce with it are yours.
