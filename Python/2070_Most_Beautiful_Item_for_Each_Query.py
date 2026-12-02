# Author: Kaustav Ghosh
# Problem: Most Beautiful Item for Each Query
# Approach: A query asks for the most beautiful item costing no more than its budget, so once the items are sorted by price the candidates for any budget are a prefix of that list and the answer is the largest beauty anywhere in it. Replacing each item's beauty with the running maximum up to its position turns the sorted list into a lookup table that is itself non-decreasing, after which each query is one binary search for the last item within budget. A budget below the cheapest item leaves an empty prefix, which the search reports and which answers zero.

class Solution(object):
    def maximumBeauty(self, items, queries):
        """
        :type items: List[List[int]]
        :type queries: List[int]
        :rtype: List[int]
        """
        import bisect
        ordered = sorted(items)
        prices = []
        finest = []
        running = 0
        for price, beauty in ordered:
            if beauty > running:
                running = beauty
            prices.append(price)
            finest.append(running)

        answer = []
        for budget in queries:
            position = bisect.bisect_right(prices, budget)
            answer.append(finest[position - 1] if position else 0)
        return answer
