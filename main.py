#!/usr/bin/env python3
"""Exact 0/1 knapsack batch solver for make.fun bounty
"0/1 Knapsack Blitz: Fastest Solver Wins"
(u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313, $2,
closes 2026-12-11 22:00 UTC / 2026-12-12 05:00 WIB), by @piratedyan-02.

Reads a batch from stdin: first line T, then per case a line with N and W,
then N lines of weight and value. Writes one line per case: the maximum
achievable total value within capacity W. Exact optimal integer answers,
standard library only, no network.

Method (hybrid, chosen per case after preprocessing):
  * drop items heavier than W; zero-weight items add their value for free;
  * drop dominated items (another item is no heavier and no less valuable);
  * N <= 34: meet-in-the-middle with Pareto-pruned subset lists;
  * else small W: classic 0/1 DP over capacity (list, reversed loop);
  * else small total value: DP over value (min weight per value);
  * else: Pareto-frontier DP (nondominated (weight, value) states).
All paths are exact; the choice only affects speed.
"""

import sys
from bisect import bisect_right


def pareto_prune(pairs):
    """Keep only nondominated (weight, value) pairs, sorted by weight."""
    pairs.sort()
    out = []
    best_v = -1
    for w, v in pairs:
        if v > best_v:
            out.append((w, v))
            best_v = v
    return out


def solve_mitm(items, W):
    n = len(items)
    half = n // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        res = [(0, 0)]
        for w, v in part:
            res += [(w + sw, v + sv) for sw, sv in res if w + sw <= W]
        return pareto_prune(res)

    A = subsets(left)
    B = subsets(right)
    bw = [w for w, _ in B]
    bv = [v for _, v in B]
    best = 0
    for w, v in A:
        i = bisect_right(bw, W - w) - 1
        if i >= 0 and v + bv[i] > best:
            best = v + bv[i]
    return best


def solve_weight_dp(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        # RHS is fully built from the old dp before assignment, so the
        # 0/1 property holds; list comprehension beats a Python for-loop.
        tail = dp[w:]
        head = dp[: W + 1 - w]
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(tail, head)]
    return dp[W]


def solve_value_dp(items, W, total_v):
    INF = W + 1
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        # RHS built from old dp first, so each item is used at most once.
        tail = dp[v:]
        head = dp[: total_v + 1 - v]
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(tail, head)]
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def solve_frontier(items, W):
    states = [(0, 0)]  # (weight, value), Pareto-optimal, weight ascending
    for w, v in items:
        merged = []
        i = j = 0
        new = [(sw + w, sv + v) for sw, sv in states if sw + w <= W]
        # merge two ascending-weight lists, keep max value so far
        a = states
        b = new
        la, lb = len(a), len(b)
        i = j = 0
        best_v = -1
        out = []
        while i < la or j < lb:
            if j >= lb or (i < la and a[i][0] <= b[j][0]):
                cand = a[i]
                i += 1
            else:
                cand = b[j]
                j += 1
            if cand[1] > best_v:
                out.append(cand)
                best_v = cand[1]
        states = out
    return states[-1][1] if states else 0


def solve_case(items, W):
    base = 0
    kept = []
    for w, v in items:
        if w <= 0:
            if v > 0:
                base += v
            continue
        if w > W or v <= 0:
            continue
        kept.append((w, v))
    if not kept:
        return base
    # NOTE: no pairwise "dominance" filter here: in 0/1 knapsack an item
    # that looks dominated can still belong to the optimum together with
    # its dominator (e.g. (3,15) and (14,15) at W=36 both belong), so
    # dropping it would lose the optimum.
    items = kept
    n = len(items)
    if n <= 34:
        return base + solve_mitm(items, W)
    total_v = sum(v for _, v in items)
    cost_w = n * (W + 1)
    cost_v = n * (total_v + 1)
    if W <= 1000000 and cost_w <= 10_000_000:
        return base + solve_weight_dp(items, W)
    if total_v <= 1000000 and cost_v <= 10_000_000:
        return base + solve_value_dp(items, W, total_v)
    if cost_w <= cost_v and cost_w <= 100_000_000:
        return base + solve_weight_dp(items, W)
    if cost_v <= 100_000_000:
        return base + solve_value_dp(items, W, total_v)
    return base + solve_frontier(items, W)


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    t = data[0]
    idx = 1
    out = []
    for _ in range(t):
        n = data[idx]
        W = data[idx + 1]
        idx += 2
        items = []
        for _ in range(n):
            items.append((data[idx], data[idx + 1]))
            idx += 2
        out.append(str(solve_case(items, W)))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
