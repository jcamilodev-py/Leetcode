from typing import Counter


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        c = Counter(arr)

        for i in arr:
            if c[i] == 1:
                k-=1
                if k == 0:
                    return i

        return ""





s = Solution()
print(s.kthDistinct(arr = ["d","b","c","b","c","a"], k = 2))