from collections import defaultdict
import heapq


class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        e = defaultdict(list)

        for u, v, w in times:
            e[u-1].append((v-1, w))

        min_heap = [(0, k-1)]

        dist = [float("inf")] * n

        dist[k-1] = 0


        while min_heap:
            w1, n1 = heapq.heappop(min_heap)
            if w1 > dist[n1]:
                continue

            for n2, w2 in e[n1]:
                if w1 + w2 < dist[n2]:
                    dist[n2] = w1+w2
                    heapq.heappush(min_heap,(w1 + w2, n2))


        return max(dist) if max(dist) != float("inf") else -1
        




s = Solution()
print(s.networkDelayTime(times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2))