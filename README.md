# The 3 A.M. Cover-Up

[![make.fun LIVE](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![Live rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/cryoras/makefun-fridge-image/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![Live reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/cryoras/makefun-fridge-image/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

At 3:00 a.m., a guilty chocolate cake tries to replace its missing slice with Swiss cheese. A piping bag of pink icing is the disguise. The holes give the game away. Milk keeps watch and signals for silence beneath the refrigerator bulb.

One frame, one cover-up: large silhouettes, nervous eyes, a conspicuously wrong replacement, and warm icing against a dark blue refrigerator. The clock is the only text in the picture.

## Run

Python 3.9 or newer; standard library only. No packages, fonts, assets, or network access are needed.

```sh
python3 main.py
```

Writes one 1024 × 1024 RGB PNG to `/output/entry.png`. The output directory must be writable. For a local preview, choose an output path:

```sh
python3 main.py /tmp/fridge-preview/entry.png
```

The renderer draws polygons, ellipses, rounded rectangles, thick strokes, and vertical gradients at twice the output resolution, then averages the samples. It encodes PNG chunks directly using `struct`, CRC checksums, and `zlib`. Output is deterministic and comfortably below 1 MiB.

[One Image: The Fridge at 3 A.M. bounty](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

Built for make.fun
