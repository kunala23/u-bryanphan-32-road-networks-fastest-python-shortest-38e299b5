from _heapq import heappush, heappop, heapify
from os import listdir

def main():
    name = listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        a = list(map(int, f.read().split()))
    push = heappush
    pop = heappop
    INF = 1 << 62
    pos = 1
    out = []
    append = out.append
    for _ in range(a[0]):
        N = a[pos]; M = a[pos + 1]; S = a[pos + 2]; pos += 3
        hubs = a[pos:pos + S]; pos += S
        end = pos + 3 * M
        if S == N or M == 0:
            # Every node is a hub, or no roads leave the hubs: the
            # reachable set is exactly the hubs, all at distance 0
            # (when S == N that is all N nodes). Skip building the
            # adjacency lists and running Dijkstra entirely.
            append(f"{N if S == N else S} 0")
            pos = end
            continue
        if N * N < M:
            # Dense map: many parallel roads. Keep only the shortest
            # road for each ordered pair (self-loops never help).
            best = [INF] * (N * N)
            for i in range(pos, end, 3):
                u = a[i]; v = a[i + 1]
                if u != v:
                    idx = u * N + v
                    w = a[i + 2]
                    if w < best[idx]:
                        best[idx] = w
            adj = [[(v, w) for v, w in enumerate(best[u * N:(u + 1) * N])
                    if w != INF] for u in range(N)]
        else:
            adj = [[] for _ in range(N)]
            for i in range(pos, end, 3):
                adj[a[i]].append((a[i + 1], a[i + 2]))
        pos = end
        dist = [INF] * N
        for h in hubs:
            dist[h] = 0
        # Heap entries pack (distance, node) into one int: node < 8192.
        heap = list(hubs)
        heapify(heap)
        done = bytearray(N)
        cnt = 0
        tot = 0
        while heap:
            e = pop(heap)
            u = e & 8191
            if done[u]:
                continue
            done[u] = 1
            d = e >> 13
            cnt += 1
            tot += d
            if cnt == N:
                break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, nd << 13 | v)
        append(f"{cnt} {tot}")
    with open('/output/' + name[:-2] + 'out', 'w') as f:
        f.write('\n'.join(out) + '\n')

main()
