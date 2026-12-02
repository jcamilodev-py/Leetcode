class Solution:
    def lengthAfterTransformations(self, s: str, t: int) -> int:
        mod = 10 ** 9 + 7
        c = [0] * 26

        for i in s:
            c[ord(i) - ord("a")] +=1

        for _ in range(t):
            temp = [0] * 26

            for i in range(26):
                if i == 25:
                    temp[0] = (temp[0] + c[i]) % mod
                    temp[1] = (temp[1] + c[i]) % mod
                else:
                    temp[i+1] = (temp[i+1] + c[i]) % mod

            c = temp
        return sum(c) % mod
            
                

s = Solution()
print(s.lengthAfterTransformations("abcyy", t = 2))