class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        i = 0

        n = len(s)
        for j in words:
            m = len(j)
            for x in range(m):
                if s[i] != j[x]:
                    return False
                i+=1
                if i == n:
                    if x == m-1:
                        return True
                    return False
        return False





s = Solution()
print(s.isPrefixString(s = "iloveleetcode", words = ["i","love","leetcode","apples"]))