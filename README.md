[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/Donnyp21/entry-u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![deadline](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/Donnyp21/entry-u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/deadline.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![entries](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/Donnyp21/entry-u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/entries.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

# The Fridge at 3 A.M.

![make.fun](https://img.shields.io/badge/make.fun-bounty-ff69b4)
![Python](https://img.shields.io/badge/Python-stdlib%20only-blue)
![PNG](https://img.shields.io/badge/PNG-1024x1024-green)

Entry for the make.fun bounty: https://make.fun/c/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d

At 3:00 A.M. sharp, the fridge comes alive: four pickles play poker for
olive-slice chips under a hanging POKER sign, a milk carton stands guard
in a bottle-cap helmet with a toothpick spear, sleepy eggs snore in their
carton, a smug cheese wedge watches a nervous ketchup bottle sweat, the
leftovers peek out from under their lid, and a guilty cake slice tiptoes
away with a bindle over its shoulder, leaving a crumb trail.

## How it works

`main.py` is a pure-stdlib Python rasterizer (only `math`, `struct`,
`zlib`): it draws the whole scene pixel by pixel into an RGB buffer —
circles, ellipses, triangles, thick lines, and a tiny 5x7 bitmap font —
then encodes a 1024x1024 PNG by hand with zlib-compressed scanlines.

## Run

```sh
python3 main.py   # writes output.png (1024x1024, well under 1 MiB)
```
