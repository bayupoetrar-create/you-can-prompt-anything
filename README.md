# 🎬 You Can Prompt Anything!

**How the winners of Higgsfield's million-dollar AI film contests actually work — measured, not guessed.**

Everyone has a theory about how to make a good AI film. *"Always use start frames." "Never go past 5 seconds." "Extend is the secret."*

We stopped guessing. We opened the public project files of **34 award-winning films** from the Higgsfield Global Film Festival and Talent Contest 2026, plus the studio's own **Higgsfield Originals**, and counted what the creators really did — clip by clip, prompt by prompt.

Then we packed it into a **Claude Code plugin**. Install it, tell Claude what you want to make, and it picks the method the winners would pick.

---

## ⚡ Install in 10 seconds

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

## 🧠 What it does

**It detects the right method for your case.** Describe your film, ad or scene, and the skill tells you which approach fits, with evidence from real winners:

| If your project looks like this… | …the winners mostly did this |
|---|---|
| Recurring characters across many scenes | **Elements** (reusable character/location/prop references) |
| Strong, specific look per shot | **Still images as references** (not as start frames) |
| One long continuous action | **Video-reference continuation** from the previous clip |
| Fast coverage of a dialogue scene | **Multi-shot prompts** in a single generation |
| A bit of everything | **Hybrid** — which is what almost every winner actually did |

**It writes prompts the way winners write them.** Long, structured, sectioned prompts (the median winning video prompt is about **6,250 characters**), with a ready skeleton.

**It gives you the working order.** Script → sheets → Elements → stills → video → fixes, with what to lock before you spend credits.

---

## 📊 What we found (the fun part)

From **9,758 video clips** and **21,744 images** across the 34 winning films:

- 🏆 **No single method wins.** Nearly every winner mixes techniques.
- 🖼️ **Stills are references, not start frames.** 23 of 34 films attach reference images to half their clips or more. Start frames appear in only 5% of clips, end frames in 1%.
- 🧩 **Elements are everywhere.** 18 films use them in half their clips or more. The Film Festival grand-prize winner, *Listen to Meh*, uses them in **99%** of clips.
- 🚫 **…or nowhere.** The Talent Contest winner, *ANTHROPY*, uses **zero** Elements and about four reference images per clip instead.
- 🔗 **Continuation is a specialist tool.** Only 8 films chain clips with video references in 20% of clips or more.
- 🔊 **Audio is on** in 98% of clips.
- 🎥 **One model dominates.** Seedance 2.5 made about 94% of the video clips.
- 💸 **Winning takes iteration.** Median film: about 650 generations and 15,200 credits for under 7 minutes of screen time.

And from Higgsfield's own studio productions (**Originals**), the same picture at a much bigger scale: in 9 of the 11 projects measured so far, 70% or more of the clips carry still-image references, and start/end frames are almost never used (0–1%).

---

## 📦 What's inside

| What | Where |
|---|---|
| The skill and method-detection table | `plugins/higgsfield-bible/skills/higgsfield-film-bible/SKILL.md` |
| Method table for all 34 winners + real sample prompts per film | `…/reference/winners-prompts.md` |
| Per-film numbers (methods, models, Elements, clip lengths) | `…/data/winners-methods.json` |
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

## 🙏 Credits and fair use

All numbers were measured from **public project assets on higgsfield.ai** on 12 December 2026. Sample prompts belong to their creators and are shown with the creator's name and a link to the original project, for learning purposes.

This repository contains **no full raw dumps, no videos and no film images**. Reference notes and some prompt text are in Indonesian.

If you are a creator and want your samples removed, open an issue and they will be taken down.

This project is **not affiliated with Higgsfield**.

---

**Go make something. You can prompt anything!** ✨
