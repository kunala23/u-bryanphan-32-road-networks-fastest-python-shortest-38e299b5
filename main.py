import os
from heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        if s >= n:
            pos += 3 * m
            out_lines.append(str(n) + " 0")
            continue
        if m == 0:
            out_lines.append(str(len(set(hubs))) + " 0")
            continue
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        while pos < end:
            u = nums[pos]
            v = nums[pos + 1]
            w = nums[pos + 2]
            pos += 3
            if u != v:
                adj[u].append((v, w))
        dist = [-1] * n
        heap = []
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                heappush(heap, h)
        count = 0
        total = 0
        settled = bytearray(n)
        while heap:
            key = heappop(heap)
            node = key & 8191
            d = key >> 13
            if settled[node] or d != dist[node]:
                continue
            settled[node] = 1
            count += 1
            total += d
            if count == n:
                break
            for v, w in adj[node]:
                if settled[v]:
                    continue
                nd = d + w
                dv = dist[v]
                if dv < 0 or nd < dv:
                    dist[v] = nd
                    heappush(heap, (nd << 13) | v)
        out_lines.append(str(count) + " " + str(total))
    return "\n".join(out_lines) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(in_dir):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        result = solve(data)
        target = os.path.join(out_dir, name[:-3] + ".out")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(result)
        os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
