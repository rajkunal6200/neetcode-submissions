import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]],
                         n: int, k: int) -> int:

        graph = {i: [] for i in range(1, n + 1)}

        for u, v, w in times:
            graph[u].append((v, w))

        distance = [float("inf")] * (n + 1)
        distance[k] = 0

        heap = [(0, k)]

        while heap:

            dist, node = heapq.heappop(heap)

            if dist > distance[node]:
                continue

            for neighbor, weight in graph[node]:

                new_dist = dist + weight

                if new_dist < distance[neighbor]:

                    distance[neighbor] = new_dist

                    heapq.heappush(heap, (new_dist, neighbor))

        result = max(distance[1:])

        return result if result != float("inf") else -1