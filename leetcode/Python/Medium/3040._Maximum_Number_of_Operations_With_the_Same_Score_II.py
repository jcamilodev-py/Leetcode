from functools import cache
from typing import List


class Solution:
    def maxOperations(self, nums: List[int]) -> int:

        @cache
        def dp(i, j, target):
            if i >= j:
                return 0

            ans = 0

            if nums[i] + nums[i+1]  == target:
                ans = max(ans, 1 + dp(i+2, j, target))
            if nums[i] + nums[j] == target:
                ans = max(ans, 1 + dp(i+1, j-1, target))

            if nums[j] + nums[j-1] == target:
                ans = max(ans, 1 + dp(i, j-2, target))

            return ans
        n = len(nums)

        return max(dp(0, n-1, nums[0] + nums[1]), dp(0, n-1, nums[n-1] + nums[n-2]), dp(0, n-1, nums[0] + nums[n-1]))
            
            




s = Solution()
print(s.maxOperations([3,2,1,2,3,4]))