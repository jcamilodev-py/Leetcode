class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        seen = set()

        for u, v in edges:
            if u not in seen:
                seen.add(u)
            else:
                return u

            if v not in seen:
                seen.add(v)
            else:
                return v


s = Solution()
print(s.findCenter([[1,2],[2,3],[4,2]]))