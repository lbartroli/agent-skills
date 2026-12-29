# project-goals

An agent skill that creates, maintains and applies measurable goals for a project and its subsystems.

It interviews the project owner early to define outcomes, metrics, baselines, targets and non-goals, writes them to `GOALS.md`, and points always-on agent instructions at that file. Later, agents use the goals to prioritize work and judge whether a change helped.

## Why it exists

Without measurable goals, agents optimize for whatever is easiest to see: lines written, tickets closed, or the metric nearest to the task. That often misses what the owner actually cares about.

This skill makes success explicit. Goals say what success looks like; principles (see `design-principles`) say how to choose; research (see `empirical-research`) tests new ideas against both.

## Install

For Claude Code, clone the repo and copy this folder into your skills folder:

```bash
git clone https://github.com/lbartroli/agent-skills.git
mkdir -p ~/.claude/skills
cp -r agent-skills/skills/project-goals ~/.claude/skills/
```

Other agents that read `SKILL.md` files can use it too. Point them at this folder.

## Use

In a new or existing repo:

> Set up measurable goals for this project.

Or when deciding what to work on:

> Should we improve onboarding or cut latency first? Use our goals.

It interviews you in short rounds, shows a draft of `GOALS.md`, and stops for confirmation. After that, agents cite goal IDs when prioritizing or reviewing progress.

## What's inside

| File | What it is |
|---|---|
| `SKILL.md` | The instructions the agent follows |

## Good to know

- Works for software and other kinds of projects. Each project keeps its own `GOALS.md` at the repo root.
- It measures outcomes, not output. If a baseline can't be measured yet, it writes `unknown` instead of inventing a number.
- Confirmed targets, priorities and non-goals change only with the owner's approval.

## License

[MIT](LICENSE), by Lucas Bartroli. If you copy, modify or redistribute the skill, keep the copyright and license notice.

The goals you write with it are yours.
