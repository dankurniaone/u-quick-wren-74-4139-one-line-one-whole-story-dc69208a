"""One Line, One Whole Story — round 3.

Mechanism: a grief ritual broken by a live stranger. The caller phones a dead
mother's number every birthday just to hear the voicemail; this year a
stranger answers and mistakes the caller for their own mother. The ending
reframes the whole ritual: the number that kept one person grieving now
keeps another person waiting.

Tournament (specificity/surprise/freshness, max 15): dog-at-station 9,
brothers-not-speaking 11, chess 13, film-roll 13, time-capsule 13,
voicemail winner 14. Incumbent r2 lighthouse line scored 7 — mechanism
saturated: neighbours 1147/1148 on the round-2 board are lighthouse lines too.
"""
import os

LINE = "For six years I've called my mother's number on her birthday just to hear her voicemail, and this year a stranger answered and said, 'Mom, is that you?'"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
