class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0: return "Green"
        if timer == 30: return "Orange"
        return "Red" if 30 < timer and timer <= 90 else "Invalid"



s = Solution()
print(s.trafficSignal(timer = 60))