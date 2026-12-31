import os, glob, heapq
def locate():
    inp = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    files = sorted(glob.glob(os.path.join(inp, '*.in')))
    if files: return files[0], os.path.join(out, os.path.basename(files[0])[:-3] + '.out')
    return '/input/input.in', '/output/input.out'
def main():
    path, outpath = locate()
    with open(path, 'rb') as f: nums = map(int, f.read().split())
    it = iter(nums)
    T = next(it)
    ans = []
    for _ in range(T):
        R = next(it); C = next(it)
        cost = [next(it) for _ in range(R * C)]
        dist = [1 << 62] * (R * C)
        dist[0] = cost[0]
        pq = [(cost[0], 0)]
        target = R * C - 1
        while pq:
            d, i = heapq.heappop(pq)
            if d != dist[i]: continue
            if i == target: break
            r, c = divmod(i, C)
            if r > 0:
                j = i - C; nd = d + cost[j]
                if nd < dist[j]: dist[j] = nd; heapq.heappush(pq, (nd, j))
            if r + 1 < R:
                j = i + C; nd = d + cost[j]
                if nd < dist[j]: dist[j] = nd; heapq.heappush(pq, (nd, j))
            if c > 0:
                j = i - 1; nd = d + cost[j]
                if nd < dist[j]: dist[j] = nd; heapq.heappush(pq, (nd, j))
            if c + 1 < C:
                j = i + 1; nd = d + cost[j]
                if nd < dist[j]: dist[j] = nd; heapq.heappush(pq, (nd, j))
        ans.append(str(dist[target]))
    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    with open(outpath, 'w', encoding='utf-8', newline='\n') as f: f.write('\n'.join(ans) + ('\n' if ans else ''))
if __name__ == '__main__': main()
