import os
from heapq import heappop, heappush
from itertools import islice


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(inp)[0]
    with open(os.path.join(inp, name), "rb") as f:
        it = map(int, f.read().split())
    nxt = it.__next__
    lines = []
    push = heappush
    pop = heappop
    for _ in range(nxt()):
        n = nxt()
        m = nxt()
        s = nxt()
        hubs = [nxt() for _ in range(s)]
        adj = [[] for _ in range(n)]
        if m > 2 * n * n:
            # Dense small map: many parallel roads. Keep only the
            # shortest road per ordered pair via a flat matrix.
            inf = 1 << 62
            best = [inf] * (n * n)
            for u, v, w in islice(zip(it, it, it), m):
                idx = u * n + v
                if w < best[idx]:
                    best[idx] = w
            for u in range(n):
                adj[u] = [(v << 20) | w
                          for v, w in enumerate(best[u * n:(u + 1) * n])
                          if w != inf]
        else:
            for u, v, w in islice(zip(it, it, it), m):
                adj[u].append((v << 20) | w)
        dist = [1 << 62] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            push(heap, h)
        cnt = 0
        total = 0
        while heap:
            e = pop(heap)
            d = e >> 13
            u = e & 8191
            if d != dist[u]:
                continue
            cnt += 1
            total += d
            if cnt == n:
                break
            for e in adj[u]:
                v = e >> 20
                if dist[v] > d:
                    nd = d + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        lines.append(f"{cnt} {total}")
    with open(os.path.join(out, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(lines) + "\n")


main()
