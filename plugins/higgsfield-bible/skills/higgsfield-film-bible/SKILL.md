---
name: higgsfield-film-bible
description: Plan and prompt Higgsfield AI video and film production using methods measured from 34 contest-winning films. Use when the user wants to make a short film, scene, ad or any multi-shot video on Higgsfield (Seedance, Cinema Studio, Elements, Soul), asks which method to use (stills, character or location sheets, Elements, start/end frame, extend or continue a clip, hybrid), or asks for a shot list or video prompts.
---

# Higgsfield film bible

Decide the generation method BEFORE generating anything. Do not default to "one still per frame".

## 1. Detect the method from the brief

Read the user's case and pick a mix. Most winners are hybrids.

| If the case has... | Use | Winner evidence (share of video clips) |
|---|---|---|
| Few recurring characters, many shots | **Elements only**: save characters, locations, props as Elements (`char_x`, `loc_x`, `prop_x`), prompt each shot | Soulless 87%, Hold Your Horses 91%, The Elevator 89% |
| Composition and light must match exactly | **Elements + one scene still** attached as an image reference (not a start frame) | THE COAT 55%, Cardboard Kingdom 63%, ROAR 58% |
| Stylised or animated look, every shot designed | **Several still references, no Elements**: character sheet + location + scene still, 3–5 images per clip, give each image a role | ANTHROPY 96%, Seventh 99%, Spare Change 100% |
| Long scene, one room, dialogue, no visible cut | **Continue from the previous clip**: attach it as a video reference and state that the new clip starts on its last frame | Are You Okay, Sweetheart? 85%, Locker 53%, Little Boy 58% |
| First frame must be exact, graphic or POV look | **Start frame** | Hands Are Funny Little Things 57%, Lullaby 27% |
| Transition, morph, loop | **Start + end frame** (rare among winners, 5% at most) | — |
| A clip is nearly right | **Edit through a video reference**: name the time range to change, lock the rest | Fukushima, Lullaby |

Higgsfield's own studio productions (12 Originals, 169,095 clips) follow the same pattern at scale: 9 of 12 attach still references to 70% of clips or more, start and end frames stay at 0–1%, and only Below The Surface (70%) and Passport Rush (40%) rely on continuing from the previous clip.

State the chosen mix and why to the user before generating, and ask for approval of assets before any video.

## 2. Working order

1. Script and shot list. Mark shots that continue a previous clip and shots whose composition must be exact.
2. Image assets first (about 69% of winners' generations are images): character sheets, empty location plates, props.
3. Lock identity: Elements, or the same reference images attached to every clip.
4. Scene stills by short edits of an existing location image ("slightly more overcast", "open the gate").
5. Video on Seedance 2.5 (about 94% of winners' clips), audio on, test at 480p/720p, final at 1080p. Typical clip 6–20 s.
6. Continue long scenes from the previous clip; fix clips through a video reference instead of regenerating everything.
7. Edit, music, sound and upscale outside the generator.

## 3. Prompt skeleton (section names taken from winners' prompts)

```
SCENE CONTEXT
<what happens, who is in frame, exact number of characters>

ACTIVE REFERENCES
@char_a: <one line: who, what they do in this shot>
@loc_place: <location, time, weather>
Reference image: exact same location and lighting as the reference image.

CONTINUITY            (only when continuing)
This clip continues directly from the last frame of the reference video: same pose, same angle, same light.

ONE SINGLE CONTINUOUS SHOT (<n>s)      or      TIMELINE  Shot 1 (0-4s) ... Shot 2 (4-9s) ...
<action in time order, with physical detail: weight, contact, inertia>

CAMERA      <one move>
LIGHTING    <named sources, one shadow direction>
AUDIO       <diegetic sound only. No music.>
POSITIVE LOCKS / CONSTRAINTS   <what must stay>. No text, no watermark.
```

Winners' video prompts are long: median about 6,250 characters.

## 4. Reference files (read on demand)

- [reference/winners-prompts.md](reference/winners-prompts.md): method table for all 34 winners and real prompt samples per film, with creator and project link. Read the entry of the closest film before writing prompts.
- [reference/originals-prompts.md](reference/originals-prompts.md): the same measurements and real prompt samples for 12 Higgsfield Originals by Higgsfield Studio (Hell Grind, Zephyr, Kok Boru, Anerneq, Passport Rush and more). Read it for long-form or large-scale productions.
- [data/originals-methods.json](data/originals-methods.json): the measured numbers per Originals project.
- [data/winners-methods.json](data/winners-methods.json): the measured numbers per film (method shares, stack, Elements, clip length).
- [reference/playbook-film.md](reference/playbook-film.md): step-by-step playbook for a 4–5 minute film (Indonesian). Its correction note at the top overrides older rules below it.
- [reference/workflows-film-video.md](reference/workflows-film-video.md): Higgsfield's own workflows (Katana, short drama, character sheet, dubbing, SFX, enhance).
- [reference/workflows-product-ads-ugc.md](reference/workflows-product-ads-ugc.md): product, ads and UGC workflows.
- [reference/models.md](reference/models.md): model limits (duration, references, start/end frame, extend, audio).
- [reference/contest-research.md](reference/contest-research.md): contest facts and community sources. Partly from search summaries; see its own labels.

## 5. Limits of this data

Method shares were measured from the public assets of each project on 12 Dec 2026. "Multi-shot" and "dialogue" were detected from words in prompts, so those figures are estimates. Model names, prices and limits change: check the live model list before spending credits.
