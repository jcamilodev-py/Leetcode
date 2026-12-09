from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        dic = defaultdict(set)

        for i in mappings:
            dic[i[0]].add(i[1])

        r = 0
        i = 0
        while i < n:
            if r == m:
                return True
            if s[i] == sub[r] or s[i] in dic[sub[r]]:
                r+=1
            else:
                i-=r
                r = 0
            i+=1

        return r == m


        

s = Solution()
print(s.matchReplacement())