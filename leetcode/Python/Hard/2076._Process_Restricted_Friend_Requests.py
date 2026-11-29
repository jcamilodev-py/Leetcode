class UF:
    def __init__(self, n):
        self.p = {i: i for i in range(n)}

    def find(self, x):
        if self.p[x] != x:
            self.p[x] = self.find(self.p[x])
        return self.p[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)

        self.p[ra] = rb


class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        uf = UF(n)

        ans = []

        for i, j in requests:
            ra, rb = uf.find(i), uf.find(j)

            valid = True

            for r1, r2 in restrictions:
                rc, rd = uf.find(r1), uf.find(r2)

                if (ra == rc and rb == rd) or (ra == rd and rb == rc):
                    valid = False
                    break
            if valid:
                uf.union(i, j)
                ans.append(True)
            else:
                ans.append(False)
        return ans
        


s = Solution()
print(s.friendRequests(n = 3, restrictions = [[0,1]], requests = [[0,2],[2,1]]))