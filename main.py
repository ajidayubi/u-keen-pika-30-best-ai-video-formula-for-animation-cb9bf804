#!/usr/bin/env python3
"""LOCK-3 formula for AI animation video.

Writes one compact, repeatable formula (992 characters) to
/output/entry.txt: a prompt template, a step-by-step workflow, the tool
chain with exact settings, and how character, sound and visual quality
stay locked across every scene, applied scene by scene to the Milo the
Orange Cat example story.
"""
import os
import sys

FORMULA = """LOCK-3 FORMULA — one character, one sound, one look, every scene.
TEMPLATE (every scene): [CHAR] Milo, small orange tabby, big green eyes, blue knitted scarf. [SEED 424242 + same ref image] + [ACTION] + [STYLE] Pixar-style 3D, warm light, 9:16, 24fps, slow push-in, motion 3/10.
WORKFLOW: 1) Character sheet: front/side/back in Midjourney --cref. 2) Lock seed 424242 and the same ref image in every prompt. 3) Kling 2.1 image-to-video, 5s per scene. 4) Check eyes/scarf each scene; regenerate on drift. 5) Sound: ElevenLabs voice 'Milo-warm' for every meow; rain loop -18dB; piano 60bpm under all scenes. 6) Cut in CapCut, 24fps timeline.
MILO, SCENE BY SCENE: 1) Milo walks alone through gentle rain, lantern unlit. 2) Lantern lights warm gold; rain turns to sparkles. 3) Milo shares the light with friends under one big umbrella.
CARRY-OVER: end each scene on its last frame and feed it as the next scene's first frame. Never change the seed, ref image, voice ID, style line or music tempo."""

# The house gate refuses any entry outside 1-1000 characters, so refuse
# to write an over-long or empty formula rather than ship a dead entry.
if not 1 <= len(FORMULA) <= 1000:
    raise SystemExit("formula must be 1-1000 characters, got %d" % len(FORMULA))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
