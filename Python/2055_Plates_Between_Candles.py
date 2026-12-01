# Author: Kaustav Ghosh
# Problem: Plates Between Candles
# Approach: Within a query's window only the stretch from its first candle to its last candle can hold plates that count, because a plate outside that stretch is missing a candle on one side. So each query reduces to locating those two candles and counting the plates between them, and all three pieces are precomputed once: a running total of plates up to each position, the nearest candle at or after each position, and the nearest candle at or before each position. A query then takes the nearest candle after its left edge and the nearest candle before its right edge, and if those exist and are properly ordered the answer is the difference of the two running totals, which counts exactly the plates strictly between them.

class Solution(object):
    def platesBetweenCandles(self, s, queries):
        """
        :type s: str
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        total = len(s)
        plates = [0] * (total + 1)
        for index in range(total):
            plates[index + 1] = plates[index] + (1 if s[index] == '*' else 0)

        candle_after = [-1] * total
        nearest = -1
        for index in range(total - 1, -1, -1):
            if s[index] == '|':
                nearest = index
            candle_after[index] = nearest

        candle_before = [-1] * total
        nearest = -1
        for index in range(total):
            if s[index] == '|':
                nearest = index
            candle_before[index] = nearest

        answer = []
        for left, right in queries:
            first = candle_after[left]
            last = candle_before[right]
            if first == -1 or last == -1 or first >= last:
                answer.append(0)
            else:
                answer.append(plates[last] - plates[first + 1])
        return answer
