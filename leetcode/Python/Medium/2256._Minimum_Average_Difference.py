class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)

        p = [0] * (n+1)

        for i in range(1, n+1):
            p[i] = nums[i-1] + p[i-1]

        current = float("inf")
        ans = 0

        for i in range(1, n+1):
            v1 = p[i] // i
            v2 = (p[n] - p[i]) // max((n - i), 1)

            if abs(v1 - v2) < current:
                ans = i-1
                current = abs(v1 - v2)
        return ans


s = Solution()
print(s.minimumAverageDifference([2,5,3,9,5,3]))