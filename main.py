#!/usr/bin/env python3
"""One Diagonal Crack in a Leaning Mirror.

Entry for the make.fun bounty "One Image Prompt That Always Works"
(u-jackxyz72-one-image-prompt-that-always-works-5bffd438).

The brief asks for exactly two lines. Line one is a reusable
image-generation prompt of at most 140 characters that can be pointed
at many different subjects and still produce a believable picture.
Line two names the one concrete visual detail that the prompt forces.

Why this construction travels across subjects:

* The subject sits in brackets at the front, so swapping it is the
  only edit a user ever makes. A violinist, a lighthouse, a birthday
  cake, a sleeping dog or a row of market stalls can all be caught in
  a mirror; the rest of the sentence never has to move.
* The mirror belongs to the camera side of the scene, not to the
  subject. Indirect viewing is a universal photographic move: whatever
  stands in front of a leaning mirror gets doubled, flattened and
  slightly distanced, and the picture gains a frame inside its frame
  without any quality adjectives doing the work.
* Seen only in the mirror. Those four words forbid the easy version
  where the real subject stands beside its reflection. The viewer
  gets the reflection alone, which makes any subject feel observed
  rather than posed, and keeps the composition identical every time.
* The forced detail is one diagonal crack crossing the reflection.
  A crack is small, specific and unglamorous, which is why it
  convinces: nobody adds a cracked mirror for decoration, so the
  crack reads as evidence of a real place with a real history. The
  diagonal matters too, because it cuts against the mirror's upright
  edges and stays visible whatever the subject behind it may be.
* The chipped corner in frame anchors the mirror as a physical
  object leaning somewhere, not a floating effect. Together the
  crack and the chip explain each other in one glance.
* No generic quality words appear in either line: no stunning, no
  beautiful, no realistic, no 8k. Every word either places the
  mirror, restricts the view to the reflection, or names the crack.
* Line one stays comfortably under the 140 character ceiling, and
  line two names the forced detail plainly, as the brief requests.

The program writes the two lines to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR when that variable is set, and to the
current directory otherwise. It also prints the same two lines.
"""

import os

# Line one: the reusable prompt. Only the bracketed subject changes
# between uses; the leaning mirror and its crack stay fixed.
PROMPT_LINE = (
    "[subject] seen only in a leaning mirror, one diagonal crack "
    "crossing the reflection, chipped corner in frame"
)

# Line two: the single concrete visual detail the prompt forces,
# named on its own as the brief requires.
DETAIL_LINE = (
    "One diagonal crack crossing the subject's reflection "
    "in a leaning mirror"
)


def build_entry():
    """Return the two entry lines joined by a single newline.

    The brief caps line one at 140 characters and bans generic quality
    words, so both rules are checked here before anything is written;
    a future edit that breaks either rule fails loudly instead of
    silently producing an invalid entry.
    """
    if len(PROMPT_LINE) > 140:
        raise ValueError("prompt line exceeds 140 characters")
    banned = ("stunning", "beautiful", "realistic", "8k")
    lowered = (PROMPT_LINE + " " + DETAIL_LINE).lower()
    for word in banned:
        if word in lowered:
            raise ValueError("generic quality word present: " + word)
    return PROMPT_LINE + "\n" + DETAIL_LINE + "\n"


def main():
    """Write entry.txt to the output directory and echo it."""
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
