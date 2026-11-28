class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:

        count = [0] * (max(nums)+1)

        for i in nums:
            count[i]+=i
        n = len(count)

        dp = [0] * n

        dp[1] = count[1]

        for i in range(2, n):
            dp[i] = max(dp[i-2] + count[i], dp[i-1])

        return dp[n-1]
        


s = Solution()
print(s.deleteAndEarn([2,2,3,3,3,4]))