#!/usr/bin/env python3
"""Sorry, I Heard That Wrong - make.fun bounty entry.

Writes one line to /output/entry.txt: the apology a smart speaker gives
its owner after mishearing them. Max 140 characters, one line, UTF-8.

CANDIDATES (judged on humour first, then freshness, device voice, tightness):

1. "Sorry. You said 'play something relaxing.' I heard 'wake the baby.'
   I have apologised to the baby. It did not accept."
   (119 chars) WINNER. The undercut "It did not accept" lands late and
   sharp, the mishearing is fresh (not a song title or a name), and the
   speaker apologising to the baby sells the device voice.

2. "My apologies. You said 'turn off the lights' and I heard 'turn on
   the neighbours.' They are awake now, and they are not happy."
   Funny setup, but "the neighbours are awake" is a familiar punchline
   shape and the ending softens instead of cutting.

3. "Sorry about that. You said 'set a timer for ten minutes' and I heard
   'ten months.' Your pasta will be ready in March."
   Solid and concrete, but the joke is a plain exaggeration of a number,
   less surprising than the winner's second apology.

4. "I am sorry. You said 'remind me to call Dad' and I heard 'remind me
   to call the tax office.' They are on line one."
   Good device voice and a neat twist, but the tax-office gag is a
   well-worn trope and the punchline is predictable.

5. "Sorry. You said 'order twelve pizzas' and I heard 'call your
   mother.' The driver is here. So is your mother."
   Strong double arrival, but "call your mother" mishearings are close
   to the obvious misheard-name territory the judge is bored of.

6. "Apologies. I heard 'dim the lights' as 'delete the photos.' On the
   bright side, you look great in the dark."
   Clever last line, but deleting the owner's photos is mean-spirited
   rather than funny, and the device voice is weaker.

WINNER: candidate 1.
"""

import os

ENTRY = (
    "Sorry. You said 'play something relaxing.' "
    "I heard 'wake the baby.' "
    "I have apologised to the baby. It did not accept."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
