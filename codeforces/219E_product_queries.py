import sys
input = sys.stdin.readline

def solve():
    n = int(input())
    a = list(map(int, input().split()))

    seen = set()
    ans = [float("inf")] * n

    for i in range(n):
        if a[i] not in seen:
            seen.add(a[i])

            if a[i] == 1:
                ans[0] = 1
                break

            count = 1
            j = a[i]

            while j <= n:
                ans[j-1] = min(ans[j-1], count)
                j*=a[i]
                count+=1


    for i in range(n):
        if ans[i] == float("inf"):
            ans[i] = -1

    print(*ans)

t = int(input())
for _ in range(t):
    solve()