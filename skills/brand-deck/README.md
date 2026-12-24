# brand-deck

An agent skill that builds slide decks as a single HTML file, in your brand.

Every deck comes with dark and light themes, keyboard, dot and swipe navigation, a progress bar, and links that open on a given slide (`deck.html#3`). There is no framework and no build step: open the file and present.

**Try it:** download [`examples/ostrelle-ferries.html`](examples/ostrelle-ferries.html) and open it in a browser. Ostrelle Ferries is an invented company.

## Why it exists

Agents can write slides, but each deck comes out different. This skill fixes everything that should stay the same (layout, navigation, themes, accessibility) in a template, and leaves two things open: the brand and the content.

The brand lives in one marked block of the file: nine colors per theme, two fonts, a logo, a language. Swap the block and the same deck belongs to someone else.

## Install

For Claude Code, clone the repo and copy this folder into your skills folder:

```bash
git clone https://github.com/lbartroli/agent-skills.git
mkdir -p ~/.claude/skills
cp -r agent-skills/skills/brand-deck ~/.claude/skills/
```

Other agents that read `SKILL.md` files can use it too. Point them at this folder.

## Use

Ask for a deck and say what you have:

> Make slides for Thursday's board meeting. Our color is #8a2560, the logo is in `logo.svg`, and here are my notes.

The skill looks for your brand in earlier decks and files, asks once for what is missing, and has a rule for each gap. With no logo it shows your name as text. With one color it derives both themes. It tells you what it chose.

## What's inside

| File | What it is |
|---|---|
| `SKILL.md` | The instructions the agent follows |
| `template.html` | The deck every new one starts from |
| `scripts/check_deck.py` | Checks a finished deck: contrast in both themes, leftover filler, colors outside the brand block. Python 3.8 or later, no packages. |
| `examples/` | A finished deck |

```bash
python3 scripts/check_deck.py examples/ostrelle-ferries.html
```

## Good to know

- Needs a browser from 2023 or later, because colors are mixed in CSS.
- Web fonts are optional. The example loads Barlow from Google Fonts and uses system fonts offline.

## License

[MIT](LICENSE), by Lucas Bartroli. If you copy, modify or redistribute the skill, keep the copyright and license notice.

The decks you make with it are yours. You can use, share and sell them without crediting this project or including the license, even though they contain code from the template.
