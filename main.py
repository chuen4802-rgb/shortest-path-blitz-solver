"""Shortest Path Blitz solver.

Reads one case from /input/<id>.in and writes answers to /output/<id>.out.
One Dijkstra run (binary heap, exact integers) per distinct query source,
stopping as soon as that source's targets are all settled.
Standard library only; no stdin/stdout use.
"""

import os
from heapq import heappop, heappush


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    it = iter(nums)
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group queries by source so each source runs Dijkstra once.
    by_source = {}
    for qi in range(q):
        s = next(it)
        t = next(it)
        lst = by_source.get(s)
        if lst is None:
            by_source[s] = [(t, qi)]
        else:
            lst.append((t, qi))

    ans = [-1] * q
    # dist/seen are reused across sources: seen[u] == run means dist[u]
    # belongs to the current source, so no per-source allocation or reset.
    dist = [0] * n
    seen = [0] * n
    run = 0
    heappush_local = heappush
    heappop_local = heappop

    for s, qlist in by_source.items():
        run += 1
        # distinct targets of this source and where their answers go
        targets = {}
        for t, qi in qlist:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [qi]
            else:
                lst.append(qi)
        remaining = len(targets)

        seen[s] = run
        dist[s] = 0
        heap = [(0, s)]
        while heap and remaining:
            d, u = heappop_local(heap)
            if seen[u] != run or dist[u] != d:
                continue
            hit = targets.pop(u, None)
            if hit is not None:
                for qi in hit:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            du = d
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != run or nd < dist[v]:
                    seen[v] = run
                    dist[v] = nd
                    heappush_local(heap, (nd, v))

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "wb") as f:
        f.write("\n".join(map(str, ans)).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main()
