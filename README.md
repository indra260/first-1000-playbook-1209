[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/indra260/first-1000-playbook-1209/rank.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/indra260/first-1000-playbook-1209/reward.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

# The First $1,000 Playbook

## About

Entry for the make.fun bounty
[The First $1,000 Playbook](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519):
a plan for a newcomer with no audience and no capital to make $1,000
in their first week with an AI agent, in at most 900 characters.

The plan: rescue stale home listings, not ads. On day 1 the agent
lists 200 solo realtors in the state with a $300k+ listing up 60+
days and no video tour, and rewrites each headline as proof, at $0
start cost. On days 2-5 the human texts or emails 50 realtors a day
their own rewritten listing, offering a rebuilt pack — 45-second
photo video, new description, five posts, open-house flyer — for
$399 flat in 48 hours. About 185 ignore it, 15 reply, and the agent
makes a sample video only for repliers; closing three buyers gives
3 x $399 = $1,197 net, paid upfront by Zelle so the money lands the
same day with no card hold or fee. A $349 re-text on day 6 covers a
slow week (399 + 399 + 349 = $1,147 still clears $1,000), and
day 7 is delivery and referrals. The
twelve-candidate duel behind this polish wave is in `DUEL.md`.

## Run

```sh
python3 main.py
```

Writes the entry text plus a trailing newline to `/output/entry.txt`
(UTF-8, asserted within the 1-900 character gate). Standard library
only, deterministic: repeated runs produce identical bytes.

## Repository

https://github.com/indra260/first-1000-playbook-1209

## License

MIT — see `LICENSE`.
