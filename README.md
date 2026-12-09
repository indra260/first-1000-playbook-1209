[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/indra260/first-1000-playbook-1209/rank.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/indra260/first-1000-playbook-1209/reward.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

# The First $1,000 Playbook

## About

Entry for the make.fun bounty
[The First $1,000 Playbook](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519):
a plan for a newcomer with no audience and no capital to make $1,000 in
their first week with an AI agent, in at most 900 characters.

The plan: sell missed-job pages to plumbers, not content. On day 1 the
agent lists 240 local plumbers/HVAC firms with 20+ reviews but no site or
only Facebook and builds one template (tap-to-call, quote form, review
QR) at $0 start cost. On days 2-6 it batch-builds a named demo overnight
before each of 200 contacts (40 spares held back);
expecting 195 failures, five buyers at $249 give $1,245 gross and $1,208
net after ~3% card fees. Day 7 is delivery and referrals. The full
five-variant duel behind this choice is in `DUEL.md`.

## Run

```sh
python3 main.py
```

Writes the entry text plus a trailing newline to `/output/entry.txt`
(UTF-8, asserted within the 1-900 character gate). Standard library only,
deterministic: repeated runs produce identical bytes.

## Repository

https://github.com/indra260/first-1000-playbook-1209

## License

MIT — see `LICENSE`.
