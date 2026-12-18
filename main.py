import os
from _heapq import heappop, heappush


def solve():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    pos = 0
    t = nums[pos]
    pos += 1
    lines = []
    INF = 1 << 62
    for _ in range(t):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        if s == n or m == 0:
            # Every node is a hub, or no roads leave the hubs: the answer
            # is just the hub count at distance 0. Skip the road block.
            pos += 3 * m
            lines.append(str(s) + " 0")
            continue
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        while pos < end:
            adj[nums[pos]].append((nums[pos + 1], nums[pos + 2]))
            pos += 3
        dist = [INF] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)
        # heap entries pack (distance, node) as distance * 8192 + node;
        # hub entries are just the node since their distance is 0.
        count = 0
        total = 0
        while heap:
            packed = heappop(heap)
            d, u = divmod(packed, 8192)
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, nd * 8192 + v)
        lines.append(str(count) + " " + str(total))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(lines) + "\n")


solve()
