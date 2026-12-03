class Solution:
    def equationsPossible(self, equations: list[str]) -> bool:
        parent = list(range(26))

        def find(x):
            if x != parent[x]:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            ra, rb = find(a), find(b)

            if ra != rb:
                parent[rb] = ra


        for i in equations:
            if i[1] == "=":
                union(ord(i[0]) - 97, ord(i[3]) - 97)

        for i in equations:
            if i[1] == "!":
                if find(ord(i[0]) - 97) ==  find(ord(i[3]) - 97):
                    return False
        return True

    

s = Solution()
print(s.equationsPossible(["b==a","b==c","c!=a"]))