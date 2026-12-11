# Author: Kaustav Ghosh
# Problem: Minimum Cost to Reach City With Discounts
# Approach: How cheaply a city can be reached depends not only on the city but also on how many discounts have been spent getting there, since holding more of them in reserve may pay off later, so the search runs over pairs of city and discounts used. Every edge then offers two ways forward, at full toll keeping the count as it is or at half toll spending one more, and a shortest-path search by increasing cost settles those pairs in order. Because the first time the destination comes off the queue its cost is already final, the search can stop there, and a destination never reached at all leaves the answer as the stated failure value.

class Solution(object):
    def minimumCost(self, n, highways, discounts):
        """
        :type n: int
        :type highways: List[List[int]]
        :type discounts: int
        :rtype: int
        """
        import heapq
        neighbours = [[] for _ in range(n)]
        for first, second, toll in highways:
            neighbours[first].append((second, toll))
            neighbours[second].append((first, toll))

        INFINITE = float('inf')
        best = [[INFINITE] * (discounts + 1) for _ in range(n)]
        best[0][0] = 0
        queue = [(0, 0, 0)]
        while queue:
            cost, city, used = heapq.heappop(queue)
            if cost > best[city][used]:
                continue
            if city == n - 1:
                return cost
            for following, toll in neighbours[city]:
                full = cost + toll
                if full < best[following][used]:
                    best[following][used] = full
                    heapq.heappush(queue, (full, following, used))
                if used < discounts:
                    half = cost + toll // 2
                    if half < best[following][used + 1]:
                        best[following][used + 1] = half
                        heapq.heappush(queue, (half, following, used + 1))
        return -1
