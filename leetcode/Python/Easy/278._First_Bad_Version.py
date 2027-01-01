# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        i = 1

        while i < n:
            m = i + (n - i) // 2

            if isBadVersion(m):
                n = m
            else:
                i = m+1
        return i
                
                        



s = Solution()
print(s.firstBadVersion(5))