import sys
import os
import heapq

def solve():
    input_dir = '/input'
    if os.path.exists(input_dir):
        files = os.listdir(input_dir)
        if not files: return
        filename = files[0]
        with open(os.path.join(input_dir, filename), 'rb') as f:
            data = f.read().split()
        out_path = os.path.join('/output', filename.replace('.in', '.out'))
    else:
        data = sys.stdin.read().split()
        out_path = None

    it = map(int, data)
    try:
        T = next(it)
    except StopIteration:
        return

    heappush = heapq.heappush
    heappop = heapq.heappop
    INF = 10**18
    results = []

    for _ in range(T):
        N, M, S = next(it), next(it), next(it)
        hubs = [next(it) for _ in range(S)]
        
        head = [-1] * N
        to = [0] * M
        weight = [0] * M
        next_edge = [-1] * M
        
        for i in range(M):
            u, v, w = next(it), next(it), next(it)
            to[i] = v
            weight[i] = w
            next_edge[i] = head[u]
            head[u] = i
            
        dist = [INF] * N
        pq = []
        for h in hubs:
            dist[h] = 0
            heappush(pq, h)
            
        while pq:
            packed = heappop(pq)
            d = packed >> 13
            u = packed & 8191
            
            if d > dist[u]:
                continue
                
            e = head[u]
            while e != -1:
                v = to[e]
                new_d = d + weight[e]
                if new_d < dist[v]:
                    dist[v] = new_d
                    heappush(pq, (new_d << 13) | v)
                e = next_edge[e]
        
        count = 0
        total_dist = 0
        for d in dist:
            if d != INF:
                count += 1
                total_dist += d
        results.append(f"{count} {total_dist}")

    output = "\n".join(results) + "\n"
    if out_path:
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(output)
    else:
        sys.stdout.write(output)

if __name__ == '__main__':
    solve()
