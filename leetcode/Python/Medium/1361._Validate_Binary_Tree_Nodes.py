class Solution:
    def validateBinaryTreeNodes(self, n: int, leftChild: list[int], rightChild: list[int]) -> bool:
        seen = set()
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


        for i in range(n):
            if leftChild[i] in seen or leftChild[i] != -1 and not union(i, leftChild[i]):
                return False
            if rightChild[i] in seen or rightChild[i] != -1 and not union(i, rightChild[i]):
                return False
            if leftChild[i] != -1:
                seen.add(leftChild[i]) 
            if rightChild[i] != -1:
                seen.add(rightChild[i])

        root = find(0)

        for i in range(1, n):
            if find(i) != root:
                return False

        return True



s = Solution()
print(s.validateBinaryTreeNodes(n = 3, leftChild = [1,-1,-1], rightChild = [-1,-1,1]))