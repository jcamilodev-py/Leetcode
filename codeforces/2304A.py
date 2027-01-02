import sys
input = sys.stdin.readline

def solve():
    n = int(input())

    s = list(map(int, input().split()))

    ans = max(s[0]-1, s[-1]-1)

    for i in range(1, n-1):
        ans = max(ans, s[i]-2)

    print(ans)


t = int(input())

for _ in range(t):
    solve()1