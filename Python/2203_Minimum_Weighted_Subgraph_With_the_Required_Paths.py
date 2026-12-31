# Author: Kaustav Ghosh
# Problem: Minimum Weighted Subgraph With the Required Paths
# Approach: Both sources have to reach the same destination, so the chosen subgraph is two paths that run separately for a while and then share a common tail; the first node where they meet determines everything, because from there a single shortest path to the destination serves both and each source should reach that node as cheaply as possible. Weights are counted once even where the paths overlap before meeting, but any overlap before the meeting point can be re-read as meeting earlier, so taking the best meeting node over all nodes never overcounts. That leaves three shortest-path trees: one from each source on the graph as given, and one from the destination on the graph with every edge reversed, which gives the distance from any node to the destination.

from heapq import heappush, heappop

class Solution(object):
    def minimumWeight(self, n, edges, src1, src2, dest):
        """
        :type n: int
        :type edges: List[List[int]]
        :type src1: int
        :type src2: int
        :type dest: int
        :rtype: int
        """
        forward = [[] for _ in range(n)]
        backward = [[] for _ in range(n)]
        for a, b, weight in edges:
            forward[a].append((b, weight))
            backward[b].append((a, weight))

        INFINITE = float('inf')

        def shortest(start, graph):
            distance = [INFINITE] * n
            distance[start] = 0
            heap = [(0, start)]
            while heap:
                far, node = heappop(heap)
                if far > distance[node]:
                    continue
                for nxt, weight in graph[node]:
                    through = far + weight
                    if through < distance[nxt]:
                        distance[nxt] = through
                        heappush(heap, (through, nxt))
            return distance

        from_first = shortest(src1, forward)
        from_second = shortest(src2, forward)
        to_dest = shortest(dest, backward)

        best = INFINITE
        for node in range(n):
            total = from_first[node] + from_second[node] + to_dest[node]
            if total < best:
                best = total
        return -1 if best == INFINITE else best
