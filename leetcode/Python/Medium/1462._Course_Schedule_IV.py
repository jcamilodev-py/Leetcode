class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:

        floyd = [[False] * numCourses for _ in range(numCourses)]

        for i in range(numCourses):
            floyd[i][i] = True

        for i, j in prerequisites:
            floyd[i][j] = True

        for k in range(numCourses):
            for i in range(numCourses):
                for j in range(numCourses):
                    floyd[i][j] = floyd[i][j] or floyd[i][k] and floyd[k][j]
        n = len(queries)

        ans = [0] * n

        for i in range(n):
            ans[i] = floyd[queries[i][0]][queries[i][1]]

        return ans
                
            
            

s = Solution()
print(s.checkIfPrerequisite(numCourses = 3, prerequisites = [[1,2],[1,0],[2,0]], queries = [[1,0],[1,2]]))