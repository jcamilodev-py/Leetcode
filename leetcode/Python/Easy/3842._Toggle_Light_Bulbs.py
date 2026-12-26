class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        seen = set()

        for i in bulbs:
            if i not in seen:
                seen.add(i)
            else:
                seen.remove(i)
        return list(sorted(seen))




s = Solution()
print(s.toggleLightBulbs([10,30,20,10]))