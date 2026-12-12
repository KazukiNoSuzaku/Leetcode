# Author: Kaustav Ghosh
# Problem: Detonate the Maximum Bombs
# Approach: One bomb setting off another is a one-way relationship, since a bomb with a wide blast can reach a distant bomb whose own radius is too small to reach back, so the bombs form a directed graph and the question is which starting bomb reaches the most others. Edges are decided by comparing the squared distance between two centres against the squared radius, which keeps the test in exact integers and avoids a square root. With at most a hundred bombs, a search outward from every bomb in turn is cheap, and the largest set of bombs any single search reaches is the answer.

class Solution(object):
    def maximumDetonation(self, bombs):
        """
        :type bombs: List[List[int]]
        :rtype: int
        """
        from collections import deque
        total = len(bombs)
        reaches = [[] for _ in range(total)]
        for first in range(total):
            x, y, radius = bombs[first]
            for second in range(total):
                if first == second:
                    continue
                other_x, other_y, _ = bombs[second]
                gap_x = x - other_x
                gap_y = y - other_y
                if gap_x * gap_x + gap_y * gap_y <= radius * radius:
                    reaches[first].append(second)

        best = 0
        for start in range(total):
            seen = [False] * total
            seen[start] = True
            count = 1
            queue = deque([start])
            while queue:
                bomb = queue.popleft()
                for following in reaches[bomb]:
                    if not seen[following]:
                        seen[following] = True
                        count += 1
                        queue.append(following)
            if count > best:
                best = count
        return best
