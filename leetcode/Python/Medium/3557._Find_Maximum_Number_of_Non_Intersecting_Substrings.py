class Solution:
    def maxSubstrings(self, word: str) -> int:
        dic = {}

        ans = 0

        for i, j in enumerate(word):
            if j in dic:
                if  i - dic[j] >= 3:
                    ans+=1
                    dic.clear()
            else:
                dic[j] = i
        return ans




s = Solution()
print(s.maxSubstrings("aaaeaaa"))