import heapq


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:

        n = len(points)
        adj = {i: [] for i in range(n)}

        for i in range(n):
            x1, y1 = points[i][0], points[i][1]
            for j in range(i, n):
                x2, y2 = points[j][0], points[j][1]

                adj[i].append([abs(x1 - x2) + abs(y1 - y2), j])
                adj[j].append([abs(x1 - x2) + abs(y1 - y2), i])

        ans = 0
        seen = set()
        count = 0
        d = [[0,0]]
        while count < n:
            cost, i = heapq.heappop(d)
            if i in seen:
                continue
            ans+=cost
            seen.add(i)
            count+=1

            for c, nei in adj[i]:
                if nei not in seen:
                    heapq.heappush(d, [c, nei])
        return ans



s = Solution()
print(s.minCostConnectPoints([[0,0],[2,2],[3,10],[5,2],[7,0]]))

