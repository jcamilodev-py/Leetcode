from collections import deque


class Solution:
    def largestPathValue(self, colors: str, edges: list[list[int]]) -> int:
        n = len(colors)
        adj = {i: [] for i in range(n)}
        indegree = {i:0 for i in range(n)}
        words = [[0] * 26 for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            indegree[v]+=1

        d = deque(i for i in indegree if indegree[i] == 0)

        count = 0
        ans = 0

        while d:
            v = d.pop()
            count+=1
            words[v][ord(colors[v]) - ord('a')] +=1
            ans = max(ans, max(words[v]))

            for j in adj[v]:
                for c in range(26):
                    words[j][c] = max(words[j][c], words[v][c])

                indegree[j]-=1
                if indegree[j] == 0:
                    d.append(j)
        
        return ans if count == n else -1

            

s = Solution()
print(s.largestPathValue(colors = "abaca", edges = [[0,1],[0,2],[2,3],[3,4]]))