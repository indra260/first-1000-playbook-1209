"""Write the First $1,000 Playbook entry to /output/entry.txt.

Deterministic, standard library only. The text is the duel winner from
DUEL.md: five $249 missed-job pages sold to local plumbers/HVAC firms.
Arithmetic check: 5 * 249 = 1245 gross, minus ~3% card fees (37) = 1208.
"""

import os

ENTRY = (
    "Sell missed-job pages to plumbers, not content. No audience needed.\n"
    "Day 1, today: agent lists 240 local plumbers/HVAC firms with 20+ "
    "reviews but no site or only Facebook, builds one template: "
    "tap-to-call, quote form to owner's email, Google-review QR. Start: "
    "$0, free subdomain; buyer pays for a domain later.\n"
    "Days 2-6: agent batch-builds each demo overnight from the firm's "
    "listing. You call/visit 40/day (200 total, 40 spares): 'Your demo "
    "is live; $249 "
    "puts it on your number today - one $300 job covers it.' Expect 180 "
    "ignore/no, 20 talks, 5 buyers (2.5%).\n"
    "Ramp D2-D6: 1+1+1+2+0. 5 x $249 = $1,245, upfront by card link "
    "before go-live; agent clones/tests each in 30 min.\n"
    "Fees ~3% = $37. Net $1,208 in week one, despite 195 failures. "
    "Day 7: finish delivery, ask each buyer for two rival referrals."
)


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 900, f"entry gate: {len(text)} chars"
    assert 5 * 249 - 37 == 1208 >= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
