from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        return sum(sorted(Counter(s).values(), reverse=True)[k:])


s = Solution()
print(s.minDeletion("fgcww", k = 2))