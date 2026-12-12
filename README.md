<p align="center">
  <img src="assets/hero.jpg" alt="You Can Prompt Anything! A surreal fashion editorial: a model in a gown made of glowing film strips on a salt lake at dusk" width="100%">
</p>

<h1 align="center">You Can Prompt Anything!</h1>

<p align="center">
  <b>How the winners of Higgsfield's million-dollar AI film contests actually work. Measured, not guessed.</b>
</p>

<p align="center">
  <img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-ff7a66?style=for-the-badge">
  <img alt="34 winning films" src="https://img.shields.io/badge/films%20measured-34-16224d?style=for-the-badge">
  <img alt="9,758 video clips" src="https://img.shields.io/badge/video%20clips-9%2C758-16224d?style=for-the-badge">
  <img alt="21,744 images" src="https://img.shields.io/badge/images-21%2C744-16224d?style=for-the-badge">
  <img alt="12 Higgsfield Originals" src="https://img.shields.io/badge/Originals-12-16224d?style=for-the-badge">
</p>

<p align="center">
  <a href="#install-in-10-seconds">Install</a> ·
  <a href="#what-it-does">What it does</a> ·
  <a href="#the-workflow">Workflow</a> ·
  <a href="#what-we-found">Findings</a> ·
  <a href="#whats-inside">Contents</a> ·
  <a href="#faq">FAQ</a>
</p>

---

Everyone has a theory about how to make a good AI film. *"Always use start frames." "Never go past 5 seconds." "Extend is the secret."*

We stopped guessing. We opened the public project files of **34 award-winning films** from the Higgsfield Global Film Festival and Talent Contest 2026, plus the studio's own **Higgsfield Originals**, and counted what the creators really did — clip by clip, prompt by prompt.

Then we packed it into a **Claude Code plugin**. Install it, tell Claude what you want to make, and it picks the method the winners would pick.

---

## Install in 10 seconds

In Claude Code:

```
/plugin marketplace add bayupoetrar-create/you-can-prompt-anything
```

```
/plugin install higgsfield-bible@higgsfield-bible
```

Now just ask:

> *"I want a 4-minute realistic short film, two characters, one house, lots of dialogue. How should I build it on Higgsfield?"*

Claude loads the `higgsfield-film-bible` skill by itself. You can also call it directly with `/higgsfield-bible:higgsfield-film-bible`.

---

## What it does

**It detects the right method for your case.** Describe your film, ad or scene, and the skill tells you which approach fits, with evidence from real winners. Most winners are hybrids, so the answer is usually a mix.

<p align="center"><img src="assets/panel-detector.webp" alt="Method detector: case on the left, the method winners used on the right, with example films" width="100%"></p>

**It writes prompts the way winners write them.** Long, structured, sectioned prompts (the median winning video prompt is about **6,250 characters**), with a ready skeleton.

**It gives you the working order**, with what to lock before you spend credits.

---

## The workflow

<p align="center"><img src="assets/panel-workflow.webp" alt="Seven-step workflow: script, image assets, lock identity, scene stills, video, continue and fix, finish" width="100%"></p>

---

## What we found

<p align="center"><img src="assets/panel-numbers.webp" alt="Share of 9,758 winning video clips by method: still reference 63%, Elements 50%, multi-shot 35%, video reference 24%, start frame 5%, end frame 1%" width="100%"></p>

From **9,758 video clips** and **21,744 images** across the 34 winning films:

- 🏆 **No single method wins.** Nearly every winner mixes techniques.
- 🖼️ **Stills are references, not start frames.** 23 of 34 films attach reference images to half their clips or more. Start frames appear in only 5% of clips, end frames in 1%.
- 🧩 **Elements are everywhere.** 18 films use them in half their clips or more. The Film Festival grand-prize winner, *Listen to Meh*, uses them in **99%** of clips.
- 🚫 **…or nowhere.** The Talent Contest winner, *ANTHROPY*, uses **zero** Elements and about four reference images per clip instead.
- 🔗 **Continuation is a specialist tool.** Only 8 films chain clips with video references in 20% of clips or more.
- 🔊 **Audio is on** in 98% of clips.
- 🎥 **One model dominates.** Seedance 2.5 made about 94% of the video clips.
- 💸 **Winning takes iteration.** Median film: about 650 generations and 15,200 credits for under 7 minutes of screen time.

### Higgsfield Originals: the same picture at studio scale

We also measured **12 of Higgsfield Studio's own productions**: 169,095 video clips and 40,995 images, including *Hell Grind*, a 96-minute film built from 102,474 clips.

| Project | Video clips | Still ref | Elements | Video ref | Start frame |
|---|---|---|---|---|---|
| Hell Grind | 102,474 | 44% | 59% | 1% | 0% |
| Kok Boru (film) | 11,676 | 90% | 15% | 0% | 0% |
| Zephyr | 10,078 | 99% | 32% | 2% | 0% |
| Passport Rush | 9,663 | 92% | 10% | 70% | 0% |
| Anerneq | 9,374 | 97% | 70% | 16% | 0% |
| Adiliada | 7,572 | 91% | 12% | 1% | 1% |
| Below The Surface | 4,579 | 98% | 0% | 88% | 0% |
| The Trigger | 3,033 | 70% | 64% | 2% | 0% |

- In 9 of the 12 projects, 70% or more of the clips carry still-image references.
- Start and end frames are almost never used (0–1%).
- Only two projects lean on continuing from the previous clip: *Below The Surface* (70% of clips, drafted at 480p first) and *Passport Rush* (40%).

Full table and real prompt samples: [`originals-prompts.md`](plugins/higgsfield-bible/skills/higgsfield-film-bible/reference/originals-prompts.md).

---

## What's inside

| What | Where |
|---|---|
| The skill and method-detection table | `plugins/higgsfield-bible/skills/higgsfield-film-bible/SKILL.md` |
| Method table for all 34 winners + real sample prompts per film | `…/reference/winners-prompts.md` |
| Per-film numbers (methods, models, Elements, clip lengths) | `…/data/winners-methods.json` |
| 12 Higgsfield Originals: method table + real sample prompts | `…/reference/originals-prompts.md`, `…/data/originals-methods.json` |
| Playbook for a 4–5 minute film, workflows, model guide, contest research | `…/reference/` |
| Interactive dashboard with a case detector | `dashboard/` |
| Script to download the full public data of any single project | `scripts/fetch_project.py` |

### Run the dashboard

```bash
cd dashboard && python3 -m http.server 8000
```

Then open `http://localhost:8000`.

### Pull the full data of one project yourself

```bash
python3 scripts/fetch_project.py nue_nue listen-to-meh
```

---

## FAQ

**Do I need a Higgsfield account?** To generate, yes. To read the methods, prompts and numbers, no.

**Does the plugin spend my credits?** Not by itself. The skill plans and writes prompts; it asks before anything is generated.

**Is this only for films?** The data comes from films, but the reference notes also cover product shots, ads and UGC workflows.

**Why are some notes in Indonesian?** The research was written in Indonesian first. The skill, the data and all sample prompts work the same either way, and Claude reads both.

**Will the numbers go stale?** Models, prices and limits change. The method shares are a snapshot from 12 December 2026; check the live model list before spending credits.

## Roadmap

- [x] 34 contest winners: methods, stack and sample prompts
- [x] Method detector skill and dashboard
- [x] 12 Higgsfield Originals (Hell Grind, Zephyr, Kok Boru and more) as a second data set
- [ ] Cully Hill Boys (473,214 generations, the largest Original)
- [ ] English versions of the reference notes

## Contributing

Found a mistake in a number, or a film that should be here? Open an issue with the project link. Pull requests that add measured data (not opinions) are welcome.

---

## Credits and fair use

All numbers were measured from **public project assets on higgsfield.ai** on 12 December 2026. Sample prompts belong to their creators and are shown with the creator's name and a link to the original project, for learning purposes.

This repository contains **no full raw dumps, no videos and no film images**. The cover images were generated for this project. Reference notes and some prompt text are in Indonesian.

If you are a creator and want your samples removed, open an issue and they will be taken down.

This project is **not affiliated with Higgsfield**.

---

<p align="center"><img src="assets/cover-alt.jpg" alt="Alternate cover: the same film-strip gown, closer" width="70%"></p>

<p align="center"><b>Go make something. You can prompt anything!</b> ✨</p>
