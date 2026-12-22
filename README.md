# Corgi Astronaut Slurping Ramen in Zero Gravity

[![make.fun](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/kongfuchongerhao/entry-corgi207-20261223-gap/rank.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)
[![reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/kongfuchongerhao/entry-corgi207-20261223-gap/reward.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

A corgi astronaut chases the noodle that escaped its ramen cup in zero
gravity: helmet on, paws paddling, one long strand of ramen drifting
just out of reach while broth droplets orbit like tiny moons. The gag
lands at a glance — a very serious dog, a very unserious lunch.

Entry for the make.fun bounty
[u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8).

## How it works

The finished picture (1024x1024 JPEG) ships in this repository as
`entry_data.b64`, a single-line base64 payload. `main.py` — pure
standard library — decodes it, checks the JPEG markers, the 1 MiB cap
and the 1024x1024 dimensions, then writes the image atomically to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`), the
artifact the judge reads.

## Run

```sh
python3 main.py
# or: MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
