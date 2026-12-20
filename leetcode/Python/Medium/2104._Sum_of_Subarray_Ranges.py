class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        ans = 0

        for i in range(n):
            mn = float('inf')
            mx = float('-inf')

            for j in range(i, n):
                mn = min(mn, nums[j])
                mx = max(mx, nums[j])
                ans+=mx - mn
        return ans




s = Solution()
print(s.subArrayRanges([4,-2,-3,4,1]))