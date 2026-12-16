class Solution:
    def goodDaysToRobBank(self, security: list[int], time: int) -> list[int]:

        n = len(security)

        if time * 2 >= n: return []

        if time == 0: return list(range(n))
        ans = []

        dp1 = [1] * n
        dp2 = [1] * n

        for i in range(1, n):
            if security[i] <= security[i-1]:
                dp1[i] = dp1[i-1]+1

        
        for i in range(n-2, -1, -1):
            if security[i] <= security[i+1]:
                dp2[i] = dp2[i+1]+1

        for i in range(time, n-time):
            if time < dp1[i] and time < dp2[i]:
                ans.append(i)

        return ans



s = Solution()
print(s.goodDaysToRobBank([1,2,3,4,5,6], time = 1))