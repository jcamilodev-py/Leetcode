class Solution:
    def countVowelPermutation(self, n: int) -> int:
        mod = 10 ** 9 + 7

        dic = {0: [1], 1: [0, 2], 2: [0, 1, 3, 4], 3: [2, 4], 4: [0]}

        dp = [[0] * 5 for _ in range(n)]

        for i in range(5):
            dp[n-1][i] = 1


        for i in range(n-2, -1, -1):
            for j in range(5):
                total = 0

                for k in dic[j]:
                    total+=dp[i+1][k]
                dp[i][j] = total % mod

        return sum(dp[0]) % mod


s = Solution()
print(s.countVowelPermutation(2))
