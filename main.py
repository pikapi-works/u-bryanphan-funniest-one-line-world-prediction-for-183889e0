"""
Why this 2030 prediction works, in my own words.

The brief wants funny yet eerily plausible everyday
life, at most 180 characters. Subscription creep into
basic home functions is already visible, so a landlord
charging nine dollars a month for a "premium" hallway
light feels like a real 2030 listing rather than a
robot fantasy. The exact price does the believability
work: vague fees are forgettable, nine dollars is a
line item somebody would actually argue about. Dana
paying it before breakfast adds the human surrender,
the small morning moment where resistance dies before
coffee. Then the hammer is a single word, "Twice.",
which implies she paid, forgot, and paid again, or
that the light now has tiers; either reading is worse.
That one word turns a plausible annoyance into a
character story about all of us. I rejected judging
fridges, apologetic cars and AI diaries because they
are generic future jokes with no price and no victim.
The line is 124 characters, safely inside the limit.
Determinism: a fixed literal written with one newline,
byte-identical on every run, no external input at all.

Revision audit: I went back over the TEXT line and it is
124 characters against the 180-character gate. The $9
premium hallway light and Dana paying before breakfast
survived, as did the one-word closing hammer, "Twice."
"""

import os

TEXT = "In 2030, your landlord will charge $9 a month for the 'premium' hallway light, and Dana will pay it before breakfast. Twice."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT + "\n")
