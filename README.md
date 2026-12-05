[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/huahhhas/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/huahhhas/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

# The Giant's Tailor

Entry for [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) on make.fun.

`main.py` (Python 3, standard library only, no network) writes one original
four-line game pitch to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> The Giant's Tailor — you sew clothes for giants, and every giant arrives
> with a body no pattern was ever made for. In the first thirty seconds the
> giant ducks through your door, your tape measure unspools up his leg, and
> you chalk the first cut while he tries not to sneeze on the good fabric.
> Each fitting brings a new giant, a new body, a new occasion and a new
> impossible fabric, and every finished suit hangs in your shop window.

The entry is exactly 4 lines, 107 words, 556 characters, with no trailing
newline. The program includes a self-check gate: it refuses to write an
entry that is not exactly four lines or exceeds 120 words / 800 characters.
Output is deterministic — repeated runs produce byte-identical files.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```
