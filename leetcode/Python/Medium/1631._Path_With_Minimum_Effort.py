import heapq


class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        n, m = len(heights), len(heights[0])

        h = [(0,0,0)]
        seen = set()

        ans = 0

        while h:
            d, i, j = heapq.heappop(h)

            ans = max(d, ans)

            if (i,j) == (n-1, m-1):
                return ans

            seen.add((i, j))

            for di, dj in [(1,0),(-1,0),(0,1),(0,-1)]:
                ni = i+di
                nj = j+dj

                if 0 <= ni < n and 0 <= nj < m and (ni, nj) not in seen:
                    new_ans = abs(heights[i][j] - heights[ni][nj])

                    heapq.heappush(h, (new_ans, ni, nj))
        return ans





s = Solution()
print(s.minimumEffortPath([[1,2,2],[3,8,2],[5,3,5]]))