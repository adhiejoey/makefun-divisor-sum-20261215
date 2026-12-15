# Sigma Sprint — 128 Divisor Sums on a Short Leash

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/adhiejoey/makefun-divisor-sum-20261215/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/adhiejoey/makefun-divisor-sum-20261215/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Sum of all positive divisors for up to 128 integers below 2^62, in pure
standard-library Python. Like a driver who knows every shortcut home, it
never takes the long road: small primes are stripped first, primality is
proved exactly with a deterministic Miller-Rabin witness set for < 2^64,
perfect powers are peeled off with exact integer roots, and only stubborn
composites meet Pollard-Brent with batched gcd. The
factorisation folds straight into the multiplicative sigma function, and
duplicate inputs share one factorisation.

Measured, not promised: sigma verified against brute force for every
n in 2..4999; a 128-number random profile across the full range finishes
in ~0.17 s locally, well under the 0.75 s cap.

## Run it

```sh
python3 -P -s main.py < sample.txt
# grading: with MAKEFUN_INPUT_DIR set, reads $MAKEFUN_INPUT_DIR/*.in,
# writes matching *.out to $MAKEFUN_OUTPUT_DIR (default /output);
# without it, reads stdin and writes stdout
```

Input: line 1 is N (1..128), then N integers X (2 <= X < 2^62).
Output: N lines, line i is sigma(X_i).

MIT licensed.
