# SPDX-License-Identifier: MIT
"""Shortest Path Blitz: exact shortest paths, fastest solver wins.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out
(the same directories arrive as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
under the process driver).
Input: N M Q, then M directed edges "u v w" (0 <= w <= 10**12), then
Q queries "s t".  Answers are exact Python integers (paths reach ~10**16,
past float precision) or -1 when unreachable; s == t is 0.

Speed plan: one Dijkstra (binary heap) per distinct source, stopping as
soon as every target of that source is settled; repeated (s, t) pairs are
answered from a cache.  Parallel edges are collapsed to the lightest one
(self-loops dropped: with non-negative weights they can never improve a
path).  Distances live in one array reused across sources with a stamp
array, so no O(N) list is allocated per source.  Input is parsed from
bytes in one split.
"""

import os
from heapq import heappop, heappush


def main():
    # The grader mounts the case at /input and /output in Docker, and
    # under the process driver the same directories arrive as the
    # MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR environment variables.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    in_path = in_dir + "/" + name
    stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Collapse parallel edges to the lightest; drop self-loops.
    best = {}
    idx = 3
    get = best.get
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        if u == v:
            continue
        k = u * n + v
        prev = get(k)
        if prev is None or w < prev:
            best[k] = w

    adj = [[] for _ in range(n)]
    for k, w in best.items():
        u, v = divmod(k, n)
        adj[u].append((v, w))

    # Group queries by source, deduplicating repeated (s, t) pairs.
    # ans defaults to -1; s == t is answered 0 immediately.
    ans = [-1] * q
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s == t:
            ans[qi] = 0
            continue
        tgt = by_src.get(s)
        if tgt is None:
            by_src[s] = {t: [qi]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [qi]
            else:
                lst.append(qi)

    if by_src:
        # One distance array reused for all sources; `seen` stamps mark
        # which entries belong to the current source's run.
        dist = [0] * n
        seen = [0] * n
        stamp = 0
        push = heappush
        pop = heappop
        for s, tgt in by_src.items():
            stamp += 1
            dist[s] = 0
            seen[s] = stamp
            heap = [(0, s)]
            pending = len(tgt)
            tgt_get = tgt.get
            while heap and pending:
                du, u = pop(heap)
                if dist[u] != du or seen[u] != stamp:
                    continue
                lst = tgt_get(u)
                if lst is not None:
                    for qi in lst:
                        ans[qi] = du
                    pending -= 1
                    if pending == 0:
                        break
                for v, w in adj[u]:
                    nd = du + w
                    if seen[v] != stamp or nd < dist[v]:
                        seen[v] = stamp
                        dist[v] = nd
                        push(heap, (nd, v))

    os.makedirs(out_dir, exist_ok=True)
    with open(out_dir + "/" + stem + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
