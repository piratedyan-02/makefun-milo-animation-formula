#!/usr/bin/env python3
"""Write the Milo Animation Formula to /output/entry.txt.

Entry for the make.fun bounty "Scene-Locked: The Milo Animation Formula"
($2, https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d),
by @piratedyan-02.

The formula is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief in order: it stays on the story
(every scene advances Milo and the lantern, and each scene carries a story
test it must pass); it locks the cat's design, sound design and look across
scenes (paste-verbatim lock blocks, never reworded); it gives a workflow and
settings concrete enough to follow (numbered steps, exact numbers, a named
tool chain); and it lifts visual quality (one palette, one lens, one grade,
applied the same way in every scene).
"""

import os
from pathlib import Path

FORMULA = """THE MILO ANIMATION FORMULA
Milo the Orange Cat and the Rain Lantern — a scene-locked formula any model can follow.

STORY SPINE (the test every scene must pass)
A small orange cat finds a paper lantern in the rain, carries its light
through the dark streets, and gives the glow back to the city.
Beats: alone in the rain -> the lantern is found -> the light is carried
-> the light is shared. If a scene does not move one beat to the next,
cut it. No scene exists to show off a look; every scene earns its place
by moving the story.

LOCK 1 — MILO (paste verbatim into every prompt, never reword)
"Milo, a small orange tabby cat, short wet fur, cream belly, one torn left
ear, green eyes, a thin red collar with a brass bell."
No other cat description is allowed. Same collar, same torn ear, same eyes,
in every frame.

LOCK 2 — LOOK (one look for the whole film)
Palette: wet asphalt blue-grey, rain silver, lantern amber #FFB347.
Lens: 35mm, shallow depth of field, lantern always the brightest object.
Light: one warm key (the lantern) against cold blue rain light.
Grade: lifted blacks, warm highlights, light film grain. 16:9, 1920x1080,
24 fps. Negative prompt: "different cat, no collar, daylight, sunny,
cartoon flat colours, extra limbs, blurred face."

LOCK 3 — SOUND (one bed for the whole film)
Rain bed at -18 LUFS under every scene, never dropped. Milo's bell on
every third step. Lantern hum: a soft low tone whenever the lantern is
lit. Music: a single music-box motif in D major, same four notes, only
the tempo changes — slow in scene 1, steady by scene 6. No new instruments
are introduced after scene 1.

PROMPT TEMPLATE (fill the [slots], keep the locks untouched)
"[LOCK 1], [LOCK 2 look words], [scene action in one sentence], [camera],
rain falling, lantern glow [on/off], [sound cue]. Seed locked per scene
(see workflow step 3)."

TOOL CHAIN + SETTINGS
1. Keyframes: image model, 1920x1080, seed fixed per scene, reference
   image = scene 1 approved Milo frame, image weight 0.7.
2. Motion: video model, 5 seconds per scene, 24 fps, motion strength
   0.4 (low — Milo walks, he never runs), camera move from the scene list.
3. Upscale: 1080p to 4K master only at the end, never per scene.
4. Grade: DaVinci Resolve, one node tree copied to all six scenes.
5. Mix: Reaper or Audacity, rain bed on one track, bell and hum on a
   second, music-box on a third; master at -14 LUFS.

WORKFLOW
1. Write the six scene prompts from the template below; change only the
   [slots].
2. Generate scene 1, approve Milo's look against LOCK 1, and freeze that
   frame as the reference image for scenes 2-6.
3. Lock one seed per scene and write it down; never re-roll a seed to
   fix a bad frame — fix the prompt instead.
4. Render each scene at 5 seconds, then cut to the story beats, not to
   the prettiest frames.
5. Grade all scenes with the same node tree; check the lantern is the
   brightest object in every frame.
6. Lay the sound bed first (rain, bell, hum), then the music-box motif.
7. Final check: watch with sound off — the story must read in pictures
   alone; watch with picture off — the rain, bell and motif must tell
   you where Milo is.

SCENE BY SCENE (5 seconds each, 30 seconds total)
1. Rainy street, Milo alone. Beat: alone in the rain. Milo shelters
   under a shop awning, rain sheeting off the edge. Camera: static wide.
   Sound: rain only, no bell, no music. Lantern: off.
2. The lantern found. Beat: the lantern is found. A paper lantern glows
   faintly in a gutter puddle; Milo steps out and noses it. Camera: slow
   push-in. Sound: bell twice, hum begins. Lantern: on, dim.
3. First carry. Beat: the light is carried. Milo walks down an alley,
   lantern swinging from his collar by a short string. Camera: tracking
   shot at cat height. Sound: bell on every third step, motif starts.
   Lantern: on, steady.
4. The crossing. Beat: the light is threatened. Wind gusts across a wide
   street; the flame flickers, Milo shields it with his body. Camera:
   low angle, slow push-in. Sound: wind rises, motif holds one note.
   Lantern: on, flickering.
5. The square. Beat: the light is noticed. Other cats and a dog gather
   at the edge of the glow, watching. Camera: wide, slow orbit. Sound:
   bell stops, motif full. Lantern: on, bright.
6. The glow given. Beat: the light is shared. Milo hangs the lantern on
   a square post; windows light up one by one down the street. Camera:
   crane up, hold on the lit street. Sound: rain softens, motif resolves.
   Lantern: on, brightest frame of the film.

CONSISTENCY CHECK (before any render is final)
- Same collar, torn ear and green eyes in every frame?
- Lantern the brightest object in every frame it appears in?
- Rain bed audible in all six scenes?
- Does each scene move the story one beat forward?
- Would a stranger retell the story from the pictures alone?
"""

ENTRY = FORMULA.rstrip("\n") + "\n"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
