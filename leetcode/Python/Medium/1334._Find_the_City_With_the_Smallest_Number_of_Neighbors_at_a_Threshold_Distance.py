class Solution:
    def findTheCity(self, n: int, edges: list[list[int]], distanceThreshold: int) -> int:
        floyd = [[float("inf")] * n for _ in range(n)]

        for i in range(n):
            floyd[i][i] = 0

        for u,v,w in edges:
            floyd[u][v] = min(floyd[u][v], w)
            floyd[v][u] = min(floyd[u][v], w)


        for k in range(n):
            for i in range(n):
                for j in range(n):
                    floyd[i][j] = min(floyd[i][j], floyd[i][k] + floyd[k][j])
        dic = {i:0 for i in range(n)}


        for i in range(n):
            for j in range(n):
                if i != j:
                    if floyd[i][j] <= distanceThreshold:
                        dic[i]+=1

        ans = 0
        current = n

        for i in dic:
            if dic[i] < current:
                ans = i
                current = dic[i]
            elif dic[i] == current:
                ans = max(ans, i)
        return ans


                 

s = Solution()
print(s.findTheCity(n = 4, edges = [[0,1,3],[1,2,1],[1,3,4],[2,3,1]], distanceThreshold = 4))