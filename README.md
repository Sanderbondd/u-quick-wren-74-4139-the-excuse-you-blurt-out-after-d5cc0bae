# The Excuse You Blurt Out After Wiping Production

[![Competition](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/badge/competition)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Rank](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/badge/rank)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![Reward](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/badge/reward)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

A make.fun bounty entry: one line, the excuse a developer blurts out in
the first second after deleting the production database.

## The entry

> Don't panic — the replica has a full copy. It's just replicating the delete right now.

86 characters, within the 140-character gate. The joke turns on real
developer texture: a replica faithfully copies everything — including the
`DROP` that just wiped production — so the reassuring backup is busy
deleting itself at the exact moment it is invoked.

## How it works

`main.py` (Python 3, standard library only, deterministic, no network)
validates the line against the competition gate (1–140 UTF-8 characters,
a single non-blank line) and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` when unset),
then reads the file back and verifies it holds exactly the intended line.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
