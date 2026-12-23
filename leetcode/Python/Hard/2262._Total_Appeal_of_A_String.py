class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = {}

        ans = 0

        for j, c in enumerate(s):
            prev = last.get(c, -1)
            ans += (j - prev) * (n - j)
            last[c] = j

        return ans



s = Solution()
print(s.appealSum("abbca"))