# plan-and-stop

An agent skill that plans a code change and doesn't make it.

You give it a ticket or a bug. It reads the repo, reproduces the problem and shows you the evidence, asks you closed questions with options and a recommendation, and stops. When you answer, it writes a plan, criticizes it, fixes what it found and stops again. The code is left to another session.

**See it:** [`examples/late-fee.md`](examples/late-fee.md) is a full run on an invented library's late fees.

## Why it exists

Agents like to start coding. Ask one for a plan and it often fills the gaps with guesses, or fixes the thing on the way. By then the decisions are made, and you find them by reading the diff.

This skill takes the option away. Since the agent can't touch the code, what is left is to understand the problem and bring you the decisions while they are still cheap to change.

## Install

For Claude Code, clone the repo and copy this folder into your skills folder:

```bash
git clone https://github.com/lbartroli/agent-skills.git
mkdir -p ~/.claude/skills
cp -r agent-skills/skills/plan-and-stop ~/.claude/skills/
```

Other agents that read `SKILL.md` files can use it too. Point them at this folder.

## Use

```
/plan-and-stop tickets/FERN-12.md
```

Or say it in your own words:

> Members are being charged a late fee on the due day. Give me a plan, don't touch the code yet.

It comes back with questions like this one, and you answer `1B`:

> **Q-FERN-12-1: When does the due day end?**
>
> - **A)** At midnight UTC. Impact: smallest change. Evening returns are still charged.
> - **B)** At midnight in the loan's branch. Impact: nobody pays for returning on that day. Needs time zone tests.
>
> **Recommendation:** B. It is the only one that always does what the ticket asks.

"Go with your recommendations" works too. The plan always has the same eight sections: scope, out of scope, tasks, tests, risks, size, acceptance criteria and files to touch.

To implement, paste the plan into a new session. If you would rather go on in the same one, say "leave plan-and-stop".

## What's inside

| File | What it is |
|---|---|
| `SKILL.md` | The instructions the agent follows |
| `examples/` | A finished run: the questions, the answers and the plan |

## Good to know

- **It is not a plan mode.** Claude Code, Codex and Gemini CLI have a `/plan` command of their own, which is why this one has a longer name.
- **The rules are instructions, not a lock.** An agent that follows them doesn't write to your repo, but nothing enforces it. If you need a guarantee, run it with read-only permissions.
- It runs the project's existing tests, and may try things in a temporary copy outside the repo.

## License

[MIT](LICENSE), by Lucas Bartroli. If you copy, modify or redistribute the skill, keep the copyright and license notice.

The plans you make with it are yours.
