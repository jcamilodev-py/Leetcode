from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)

        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if x != parent[x]:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            ra, rb = find(a), find(b)

            if ra == rb:
                return False
            if rank[ra] < rank[rb]:
                ra, rb = rb, ra

            parent[rb] = ra

            if rank[ra] == rank[rb]:
                rank[ra]+=1

            return True

        for i, j  in pairs:
            union(i,j)

        ans = []
        dic = defaultdict(list)

        for i in range(n):
            dic[find(i)].append(s[i])

        for i in dic:
            dic[i].sort(reverse=True)

        for i in range(n):
            ans.append(dic[find(i)].pop())

        return "".join(ans)


        
s = Solution()
print(s.smallestStringWithSwaps("dcab", pairs = [[0,3],[1,2]]))