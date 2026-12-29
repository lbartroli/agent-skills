# Agent skills

Agent skills I build and use for software development and everyday work. Each one is a folder with a `SKILL.md` and everything it needs, so you can install only the ones you want.

| Skill | What it does |
|---|---|
| [brand-deck](skills/brand-deck) | Builds a slide deck as a single HTML file, in your brand, with dark and light themes |
| [design-principles](skills/design-principles) | Creates and applies durable decision principles in PRINCIPLES.md so agents choose as the project owner would |
| [empirical-research](skills/empirical-research) | Researches new ideas against principles and goals, checks assumptions with a small experiment, then recommends proceed, adapt, defer or reject |
| [plan-and-stop](skills/plan-and-stop) | Plans a code change without making it: reproduces the bug, asks you closed questions, then writes a plan for another session to implement |
| [project-goals](skills/project-goals) | Creates and applies measurable goals in GOALS.md to prioritize work and judge whether a change helped |

## Install

For Claude Code, clone the repo and copy the skill you want into your skills folder:

```bash
git clone https://github.com/lbartroli/agent-skills.git
mkdir -p ~/.claude/skills
cp -r agent-skills/skills/brand-deck ~/.claude/skills/
```

Other agents that read `SKILL.md` files can use them too. Point them at the skill's folder.

## License

[MIT](LICENSE), by Lucas Bartroli. If you copy, modify or redistribute a skill, keep the copyright and license notice.
