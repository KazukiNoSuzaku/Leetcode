# Author: Kaustav Ghosh
# Problem: All Ancestors of a Node in a Directed Acyclic Graph
# Approach: Rather than collecting ancestors per node, which would mean merging large sets along every edge, the search runs once from each node and walks forward through the graph, appending that starting node to the answer list of everything it can reach. Visiting each start in increasing order makes every answer list come out already sorted and free of duplicates without any later sorting, since a node is appended at most once per search. Each search is an explicit-stack traversal with its own visited marks, so the whole cost is one traversal per node.

class Solution(object):
    def getAncestors(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[List[int]]
        """
        following = [[] for _ in range(n)]
        for parent, child in edges:
            following[parent].append(child)

        answer = [[] for _ in range(n)]
        for start in range(n):
            seen = [False] * n
            seen[start] = True
            stack = [start]
            while stack:
                node = stack.pop()
                for nxt in following[node]:
                    if not seen[nxt]:
                        seen[nxt] = True
                        answer[nxt].append(start)
                        stack.append(nxt)
        return answer
