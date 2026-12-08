[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/piratedyan-02/makefun-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/piratedyan-02/makefun-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz: Fastest Solver Wins

Entry for the make.fun bounty **"0/1 Knapsack Blitz: Fastest Solver Wins"**
($2, https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313),
by @piratedyan-02.

An exact 0/1 knapsack batch solver in standard-library-only Python 3.13.
It reads a batch from stdin — first line `T`, then per case a line with
`N` and `W`, then `N` lines of weight and value — and writes one line per
case holding the maximum achievable total value within capacity `W`. Every
answer is the exact optimal integer value; approximate or heuristic
answers fail, so the program is exact on every path and only the method
changes with the shape of the case:

- zero-weight items add their value for free; items heavier than `W` are dropped;
- `N <= 34`: meet-in-the-middle with Pareto-pruned subset lists;
- small capacity: 0/1 DP over capacity (list-comprehension inner loop);
- small total value: DP over value (minimum weight per value);
- otherwise: Pareto-frontier DP over nondominated (weight, value) states.

Verified locally against a brute-force solver on 124 small random cases
plus edge cases (zero weight, zero capacity, empty batch) and against an
independent DP on 20 larger cases — 0 mismatches. Deterministic: two runs
on the same input write identical bytes.

## Run

```sh
python3 main.py < sample.txt
# 38
# 230
```
