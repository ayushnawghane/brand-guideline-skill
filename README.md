# Brand Guideline: a Claude skill

[![Listed on Claude Code Marketplace](https://www.claudemarketplace.net/badge/listed.svg)](https://www.claudemarketplace.net/skills/brand-guideline)

Give Claude a few photos you like. Get back a full brand guideline: colours, fonts, voice, logo rules, layouts and mock-ups, as a finished HTML page and PDF.

![Six moodboard photos next to pages of the finished guideline](examples/khatta/preview.jpg)

*KHATTA is a made-up soda brand, created to test this skill. Its moodboard photos are AI-generated.*

## Install

With the [skills](https://github.com/vercel-labs/skills) installer:

```bash
npx skills add ayushnawghane/brand-guideline-skill
# or: bunx skills add ayushnawghane/brand-guideline-skill
```

Or directly inside Claude Code (2.1.275+):

```
/plugin install brand-guideline --marketplace ayushnawghane/brand-guideline-skill
```

**Live demo:** [Open the 14-page KHATTA brand guideline](https://ayushnawghane.github.io/brand-guideline-skill/) ([PDF](https://ayushnawghane.github.io/brand-guideline-skill/brand-guideline.pdf))

Or copy it by hand:

```bash
git clone https://github.com/ayushnawghane/brand-guideline-skill
mkdir -p ~/.claude/skills
cp -R brand-guideline-skill/skills/brand-guideline ~/.claude/skills/
```

You need Python 3 for the colour checks. Claude sets up the one library it uses (Pillow) on first run. Chrome is needed for the PDF; without it you still get the HTML.

## Use it

1. Put 5 to 10 photos you like in a folder: packaging, places, posters, textures.
2. Open Claude Code in that folder.
3. Say:

> Make a brand guideline from the photos in ./moodboard. The brand is called NAME and it sells WHAT.

Want something faster? Add "quick mode" for a one-page version.

## What makes it different from a prompt

- **It uses evidence.** Every visual choice has to point to something in your photos.
- **It measures colours** from the images instead of guessing them.
- **It checks readability.** Text and background pairs are tested against WCAG contrast levels.
- **It fills in the blanks** and marks anything it had to assume.
- **It doesn't make things up** about your business, and it won't claim exact Pantone matches.

## What it doesn't do

It won't draw a final logo, check trademarks or replace a designer on a big launch. Colours need proofing before print, and font licences are yours to check. Use photos you have the right to use if any of them will appear in public work.

## Example

The full KHATTA output is in [`examples/khatta`](examples/khatta).

## Credits

Made by [Ayush Nawghane](https://github.com/ayushnawghane) ([@ayush.nawghane.dev](https://www.instagram.com/ayush.nawghane.dev/)). The idea came from a moodboard-to-brand prompt shared online; the skill, checks and script here were written from scratch.

If it saves you time, a [star](https://github.com/ayushnawghane/brand-guideline-skill) helps other people find it. Want to support my work? Get it on [Agensi](https://www.agensi.io/skills/brand-guideline).

MIT licence.
