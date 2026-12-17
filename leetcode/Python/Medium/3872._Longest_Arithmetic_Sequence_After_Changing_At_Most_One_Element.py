from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        p = [[1, 0] for _ in range(n)]

        s = [[1, 0] for _ in range(n)]

        for i in range(1, n):
            if nums[i] - nums[i-1] != p[i-1][1]:
                p[i] = [2, nums[i] - nums[i-1]]
            else:
                p[i] = [p[i-1][0]+1, nums[i] - nums[i-1]]

        for i in range(n-2, -1, -1):
            if nums[i+1] - nums[i] != s[i+1][1]:
                s[i] = [2, nums[i+1] - nums[i]]
            else:
                s[i] = [s[i+1][0]+1, nums[i+1] - nums[i]]


        ans = 1

        for i in range(n):
            if i > 0: ans = max(ans, p[i-1][0] +1)
            if i < n - 1: ans = max(ans, s[i+1][0] +1)

            if i > 0 and i < n -1:
                v = nums[i+1] - nums[i-1]

                if v % 2 != 0: continue

                target = v // 2

                l = p[i-1][0] if target == p[i-1][1] else 1
                r = s[i+1][0] if target == s[i+1][1] else 1

                ans = max(ans, l + r + 1)


        return ans
                
                
            

s = Solution()
print(s.longestArithmetic([9,7,5,10,1]))