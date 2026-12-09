[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/indra260/first-1000-playbook-1209/rank.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/indra260/first-1000-playbook-1209/reward.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

# The First $1,000 Playbook

## About

Entry for the make.fun bounty
[The First $1,000 Playbook](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519):
a plan for a newcomer with no audience and no capital to make $1,000
in their first week with an AI agent, in at most 900 characters.

The plan: sell missed-job pages to plumbers, not content. On day 1
the agent lists 240 owner-run plumbers/HVAC firms in the metro area,
rated 4.5+ with 30+ reviews, a listed phone and no website, builds
one tap-to-call / tap-to-text template at $0 start cost, and makes a
named demo for the first 40. On days 2-6 it prepares the next 40
demos each night while the human phones 40 owners a day; expecting
196 failures, four buyers at $299 give $1,196 net, paid upfront by
Zelle or cash so the money lands the same day with no card payout
hold. Forty spare firms are phoned on day 6 if sales are behind,
and day 7 is delivery and referrals. The twelve-candidate duel
behind this polish wave is in `DUEL.md`.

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
