class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        n = len(land)
        m = len(land[0])
        ans = []

        for i in range(n):
            for j in range(m):

                if not land[i][j] or (i and land[i-1][j]) or (j and land[i][j-1]):
                    continue

                r, c = i, j

                while r+1 < n and land[r+1][j]:
                    r+=1

                while c+1 < m and land[i][c+1]:
                    c+=1

                ans.append([i, j, r, c])

        return ans



s = Solution()
print(s.findFarmland([[1,0,0],[0,1,1],[0,1,1]]))