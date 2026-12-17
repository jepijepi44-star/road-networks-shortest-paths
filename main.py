import os
from heapq import heappush, heappop

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    push = heappush
    pop = heappop
    out = []
    i = 1
    for _ in range(nums[0]):
        n = nums[i]; m = nums[i + 1]; s = nums[i + 2]; i += 3
        hubs = nums[i:i + s]; i += s
        if m == 0 or s == n:
            i += 3 * m
            out.append(f"{s} 0" if m == 0 else f"{n} 0")
            continue
        adj = [[] for _ in range(n)]
        maxw = 0
        end = i + 3 * m
        for u, v, w in zip(nums[i:end:3], nums[i + 1:end:3], nums[i + 2:end:3]):
            if w > maxw:
                maxw = w
            if u != v:
                adj[u].append((v << 20) | w)
        i = end
        dist = [INF] * n
        cnt = 0
        total = 0
        if maxw <= 8:
            for hub in hubs:
                dist[hub] = 0
            buckets = {0: list(hubs)}
            bh = [0]
            while bh:
                d = pop(bh)
                for u in buckets.pop(d):
                    if dist[u] != d:
                        continue
                    cnt += 1
                    total += d
                    for e in adj[u]:
                        v = e >> 20
                        nd = d + (e & 1048575)
                        if nd < dist[v]:
                            dist[v] = nd
                            bl = buckets.get(nd)
                            if bl is None:
                                buckets[nd] = [v]
                                push(bh, nd)
                            else:
                                bl.append(v)
                if cnt == n:
                    break
        else:
            h = []
            for hub in hubs:
                dist[hub] = 0
                h.append(hub)
            while h:
                key = pop(h)
                d = key >> 13
                u = key & 8191
                if d != dist[u]:
                    continue
                cnt += 1
                total += d
                if cnt == n:
                    break
                for e in adj[u]:
                    v = e >> 20
                    nd = d + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(h, (nd << 13) | v)
        out.append(f"{cnt} {total}")
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [x for x in os.listdir(in_dir) if x.endswith(".in")]
    name = sorted(names)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    text = "\n".join(solve(data)) + "\n"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write(text)


if __name__ == "__main__":
    main()
