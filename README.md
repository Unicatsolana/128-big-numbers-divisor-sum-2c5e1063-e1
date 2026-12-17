# 128-big-numbers-divisor-sum-2c5e1063-e1

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Unicatsolana/128-big-numbers-divisor-sum-2c5e1063-e1/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Unicatsolana/128-big-numbers-divisor-sum-2c5e1063-e1/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Divisor sums for 128 big integers, factored fast enough that sigma
itself is never the bottleneck: trial division strips prime factors
below 1000, a deterministic Miller-Rabin test (exact below 2**64)
settles prime remainders, and Pollard's rho with batched gcd splits
the rest, with a perfect-square shortcut before rho runs. Sigma is
then multiplied out per prime power, and repeated inputs hit a cache.

## Run it

```sh
python3 -P -s main.py   # reads /input/<id>.in, writes /output/<id>.out
```

The first input token is the count; each following integer gets one
sigma value on its own output line. `MAKEFUN_INPUT_DIR` and
`MAKEFUN_OUTPUT_DIR` override the default directories.

---

<sub>Entered on [make.fun](https://make.fun/?ref=e576rhpe&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
