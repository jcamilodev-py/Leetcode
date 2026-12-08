from typing import List


class Solution:
    def minimumCost(self, source: str, target: str, original: List[str], changed: List[str], cost: List[int]) -> int:

        ans = 0
        floyd = [[float("inf")] * 26 for _ in range(26)]

        for i in range(26):
            floyd[i][i] = 0

        for i in range(len(original)):
            idx1 = ord(original[i]) - ord("a")
            idx2 = ord(changed[i]) - ord("a")

            floyd[idx1][idx2] = min(floyd[idx1][idx2], cost[i])

        for k in range(26):
            for i in range(26):
                for j in range(26):
                        floyd[i][j] = min(floyd[i][k] + floyd[k][j], floyd[i][j])

        for i, j in zip(source, target):
            if i != j:
                v = floyd[ord(i) - ord("a")][ord(j) - ord("a")]
                if v == float("inf"): return -1
                
                ans+=v

        return ans
                 

        



s = Solution()
print(s.minimumCost(source = "abcd", target = "abce", original = ["a"], changed = ["e"], cost = [10000]))