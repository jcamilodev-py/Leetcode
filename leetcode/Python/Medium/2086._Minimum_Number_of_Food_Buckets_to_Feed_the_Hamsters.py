class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        return -1 if "HHH" in f'H{hamsters}H' else hamsters.count('H') - hamsters.count('H.H')


s = Solution()
print(s.minimumBuckets(".H.H."))