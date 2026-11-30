class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        seen = set(nums)

        for i in nums:
            value = 0
            current = i

            while current:
                value*=10
                value+=current%10
                current//=10
            if value not in seen:
                return i
        return -1




s = Solution()
print(s.findMirrorException([19,18,18,18,91]))