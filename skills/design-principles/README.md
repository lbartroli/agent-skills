# design-principles

An agent skill that creates, maintains and applies a project's durable decision principles.

It interviews the project owner early, writes the confirmed rules to `PRINCIPLES.md`, and points always-on agent instructions at that file. Later, agents use the principles to choose between options and resolve trade-offs without asking again.

## Why it exists

Agents make design choices constantly, and each session starts from scratch. Without written principles, the same trade-off gets re-decided differently, or the owner is asked every time.

This skill turns the owner's preferences into durable rules the project keeps. Principles say how to choose; goals (see `project-goals`) say what success looks like; research (see `empirical-research`) tests new ideas against both.

## Install

For Claude Code, clone the repo and copy this folder into your skills folder:

```bash
git clone https://github.com/lbartroli/agent-skills.git
mkdir -p ~/.claude/skills
cp -r agent-skills/skills/design-principles ~/.claude/skills/
```

Other agents that read `SKILL.md` files can use it too. Point them at this folder.

## Use

In a new or existing repo:

> Set up design principles for this project.

Or when a choice has more than one reasonable option:

> We could add a cache or keep reading from the database. Decide using our principles.

It interviews you in short rounds, shows a draft of `PRINCIPLES.md`, and stops for confirmation. After that, agents cite principle IDs when a decision matters.

## What's inside

| File | What it is |
|---|---|
| `SKILL.md` | The instructions the agent follows |

## Good to know

- Works for software and other kinds of projects. Each project keeps its own `PRINCIPLES.md` at the repo root.
- It never overwrites existing instructions. If an equivalent document exists, it reuses it and points to it.
- Hard constraints always win. No other benefit offsets breaking one.

## License

[MIT](LICENSE), by Lucas Bartroli. If you copy, modify or redistribute the skill, keep the copyright and license notice.

The principles you write with it are yours.
