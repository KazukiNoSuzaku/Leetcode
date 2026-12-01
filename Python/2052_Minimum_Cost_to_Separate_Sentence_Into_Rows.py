# Author: Kaustav Ghosh
# Problem: Minimum Cost to Separate Sentence Into Rows
# Approach: Words keep their order and cannot be split, so a layout is just a choice of where the rows break, and the cheapest layout for the words from some position onward depends only on that position. Working backwards fills in those costs: if everything remaining fits on one row then it is the final row and costs nothing, which is what makes the last row free without any special bookkeeping; otherwise each possible first row is tried and charged the square of its slack plus the already-known cost of the rest. Row widths come from a prefix sum of word lengths plus the single spaces between them, and the trial loop stops as soon as a row would overflow. The whole thing runs iteratively rather than recursively because a sentence can hold a couple of thousand words.

class Solution(object):
    def minimumCost(self, sentence, k):
        """
        :type sentence: str
        :type k: int
        :rtype: int
        """
        words = sentence.split()
        count = len(words)
        prefix = [0] * (count + 1)
        for index in range(count):
            prefix[index + 1] = prefix[index] + len(words[index])

        INFINITE = float('inf')
        best = [0] * (count + 1)
        for start in range(count - 1, -1, -1):
            if prefix[count] - prefix[start] + count - start - 1 <= k:
                best[start] = 0
                continue
            cheapest = INFINITE
            after = start + 1
            while after <= count:
                width = prefix[after] - prefix[start] + after - start - 1
                if width > k:
                    break
                candidate = best[after] + (k - width) ** 2
                if candidate < cheapest:
                    cheapest = candidate
                after += 1
            best[start] = cheapest
        return best[0]
