from collections import deque
import sys
input = sys.stdin.readline

def solve():
    n, m = map(int, input().split())

    x = list(map(int, input().split()))

    dist = {}

    d = deque()

    for i in x:
        dist[i] = 0
        d.append(i)

    count = 0
    ans = []

    while len(ans) < m:
        src = d.popleft()
        # print("src: ", src)

        for v in (src - 1, src + 1):
            # print("v: ", v)

            if v not in dist and len(ans) < m:
                dist[v] = dist[src]+1
                d.append(v)
                ans.append(v)
                count += dist[v]
    print(count)
    print(*ans)
                



solve()