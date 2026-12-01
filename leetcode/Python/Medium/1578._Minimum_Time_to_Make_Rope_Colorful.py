class Solution:
    def minCost(self, colors: str, neededTime: list[int]) -> int:
        n = len(colors)

        ans = 0

        i = 0
        while i < n:
            j = i
            m = 0
            total = 0

            while j < n and colors[i] == colors[j]:
                total+= neededTime[j]
                m = max(m, neededTime[j])
                j+=1

            ans+= total - m
            i = j

        return ans



s = Solution()
print(s.minCost("bbbaaa", neededTime = [4,9,3,8,8,9]))