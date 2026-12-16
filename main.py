"""32 Road Networks: multi-source Dijkstra, least CPU.

Input: T maps; each map is 'N M S', a line of S hub indices, then M
directed edges 'u v w' with non-negative w. For each map print the
count of reachable nodes and the sum of shortest distances from the
nearest hub.
"""
import sys
from heapq import heappush, heappop

INF = 1 << 62


def solve(data):
    nums = iter(map(int, data.split()))
    try:
        t = next(nums)
    except StopIteration:
        return ""
    out = []
    for _ in range(t):
        n = next(nums); m = next(nums); s = next(nums)
        hubs = [next(nums) for _ in range(s)]
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = next(nums); v = next(nums); w = next(nums)
            adj[u].append((v, w))
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h] > 0:
                dist[h] = 0
                heappush(heap, (0, h))
        push = heappush; pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        # Single pass tally; unreachable nodes keep INF and are skipped.
        reachable = sum(1 for d in dist if d < INF)
        total = sum(d for d in dist if d < INF)
        out.append(f"{reachable} {total}")
    return "\n".join(out)


def main():
    data = sys.stdin.buffer.read()
    if not data.strip():
        # Fallback: maps handed over as files under /input.
        import glob
        parts = []
        for path in sorted(glob.glob("/input/*.in")):
            with open(path, "rb") as fh:
                parts.append(fh.read())
        data = b"\n".join(parts)
    result = solve(data)
    if result:
        sys.stdout.write(result + "\n")


if __name__ == "__main__":
    main()
