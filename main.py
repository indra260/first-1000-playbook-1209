"""Write the First $1,000 Playbook entry to /output/entry.txt.

Deterministic, standard library only. Duel winner (see DUEL.md):
three $399 stale-listing rescue packs for solo realtors, paid
upfront by Zelle so the money lands the same day.
Arithmetic check: 3 * 399 = 1197, no card fees, no start cost.
Day-6 contingency at $349 still clears: 399 + 399 + 349 = 1147.
"""

import os

ENTRY = (
    "Make your first $1,000 in 7 days rescuing stale home "
    "listings, not ads.\n"
    "Day 1, start now: agent lists 200 solo realtors in your "
    "state with a $300k+ listing up 60+ days and no video tour, "
    "and rewrites each headline as proof. Cost $0.\n"
    "Days 2-5: text/email 50/day their own rewritten listing: "
    "'I rebuild it - 45-sec photo video, new description, 5 "
    "posts, flyer - $399 flat, done in 48 hours.' Expect ~185 "
    "ignore/no, 15 replies; agent makes a sample video only for "
    "repliers. Close 3 (1.5%), about one/day from Day 3. One "
    "$400k sale pays ~$12,000 commission, so $399 is small.\n"
    "Pay upfront by Zelle: money lands same day, no card hold "
    "or fee. Agent builds each pack overnight; you check "
    "price/beds/baths. 3 x $399 = $1,197 net. If under 3 by "
    "Day 6, re-text non-buying repliers at $349. Day 7: "
    "deliver, ask each buyer for two rival referrals."
)


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 900, f"entry gate: {len(text)} chars"
    assert 3 * 399 == 1197 >= 1000
    assert 399 + 399 + 349 == 1147 >= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
