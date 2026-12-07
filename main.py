"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes a compact, repeatable formula for AI animation video to
/output/entry.txt: prompt template, workflow, tool chain and exact
settings that lock the character, the sound and the visual quality
across every scene, applied scene by scene to the Milo the Orange
Cat and the Rain Lantern story.
"""

import os

# The entry text: a single fixed string, written in two parts below.
FORMULA = (
    "FORMULA: Milo the Orange Cat and the Rain Lantern.\n"
    "TEMPLATE: '[CHARACTER] in [SETTING], [ACTION], Pixar 3D, 9:16, "
    "24fps, seed 424242.'\n"
    "CHARACTER: sheet verbatim: 'Milo, small orange tabby, big green "
    "eyes, blue knitted scarf'; fixed seed 424242; same ref "
    "milo_ref.png as start frame.\n"
    "SOUND: one voice/character: Milo's warm meow, same ElevenLabs "
    "voice; soft rain -18dB, chimes on lantern light; one piano "
    "track, 80 BPM, same mix.\n"
    "QUALITY: 9:16, 24fps, Pixar-style 3D, soft warm light, motion "
    "0.35, slow push-in, one grade.\n"
    "WORKFLOW: 1) lock sheet+seed+ref; 2) storyboard; 3) "
    "image-to-video (Runway/Kling); 4) upscale 1080p (Topaz); "
    "5) assemble in CapCut.\n"
    "SCENES: S1 Milo walks in gentle rain, lantern unlit. S2 lantern "
    "glows gold, rain turns to sparkles. S3 Milo shares light with "
    "friends under one umbrella.\n"
    "CARRY-OVER: each scene starts from the prior scene's last frame "
    "+ same sheet, seed, ref; check eyes, scarf, glow; re-render drift."
)


def main():
    """Write the formula text to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
