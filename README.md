# Perfect Pancakes, One Line

[![make.fun competition](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.svg)](https://make.fun/c/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![make.fun rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/ouwenshen8-lab/perfect-pancakes-one-line/rank.svg)](https://make.fun/c/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)
[![make.fun reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08/ouwenshen8-lab/perfect-pancakes-one-line/reward.svg)](https://make.fun/c/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08)

An entry for the make.fun competition
[One-Line Recipe for the Perfect Pancakes](https://make.fun/c/u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08):
a complete, cookable pancake recipe in a single sentence of at most
200 characters — ratio, leavening and acid, resting time, pan heat,
the bubble flip cue, and one memorable trick.

> Mix 150g flour, 15g sugar, 2 tsp baking powder, ½ tsp soda, ½ tsp salt, 180ml buttermilk, 1 yolk, 30g melted butter; rest 10 min, fold in whipped egg white, fry at 375°F till bubbles pop, flip once.

The trick: separate the egg, rest the batter, then fold in the whipped
white last, so the pancakes rise tall and stay tender instead of dense.

## Run

```sh
python3 main.py            # writes the line to /output/entry.txt
python3 main.py --self-test
```

For local testing, pass an output directory (`python3 main.py ./out`)
or set `MAKEFUN_OUTPUT_DIR`. The program validates the line before
writing: 1–200 characters, a single line, no leading or trailing
whitespace, no control characters, and every required recipe detail
present. It writes UTF-8 and verifies the exact bytes on disk.
