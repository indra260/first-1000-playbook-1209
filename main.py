"""Write the First $1,000 Playbook entry to /output/entry.txt.

Deterministic, standard library only. Duel winner (see DUEL.md):
four $299 missed-job pages for owner-run plumbers/HVAC firms, paid
upfront by Zelle/cash so the money lands the same day.
Arithmetic check: 4 * 299 = 1196, no card fees, no start cost.
"""

import os

ENTRY = (
    "Make your first $1,000 in 7 days selling missed-job pages to "
    "plumbers, not content.\n"
    "Day 1, start now: agent lists 240 owner-run plumbers/HVAC in "
    "your metro area, rated 4.5+, 30+ reviews, phone shown, no "
    "website. It builds one template (tap-to-call, tap-to-text "
    "quote, services) and named demos for the first 40. Cost $0, "
    "free subdomain; buyer registers own $12 domain.\n"
    "Days 2-6: agent makes the next 40 demos nightly and logs "
    "replies; you phone 40 owners/day (200 total, 40 spares): "
    "'Your page is live - $299 puts it on your domain today; one "
    "$350 callout covers it.' Expect 196 ignore/no, 4 buyers (2%), "
    "about one/day from Day 3.\n"
    "Pay upfront by Zelle/cash before go-live: money lands same "
    "day, no card hold or invoice. Agent clones/tests each page "
    "in 20 min. 4 x $299 = $1,196 net in week one; if under 4 by "
    "Day 6, phone the spares. Day 7: deliver, ask each buyer for "
    "two rival referrals."
)


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 900, f"entry gate: {len(text)} chars"
    assert 4 * 299 == 1196 >= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
