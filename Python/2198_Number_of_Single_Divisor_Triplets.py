# Author: Kaustav Ghosh
# Problem: Number of Single Divisor Triplets
# Approach: Whether a triplet qualifies depends only on the three values, not on which positions they came from, and the values are bounded by one hundred while the array can be far longer, so the work is done over value combinations and converted to index counts by multiplying frequencies. Each unordered combination of values is examined once and the divisor test counts a repeated value twice, matching the fact that it occupies two of the three positions. The number of ordered index triplets behind a combination is the count of its distinct arrangements times the falling product of the frequencies, which is six frequency products when all three values differ and three when two coincide; a combination of three equal values can never qualify, since their sum is three times the value and so every position divides it.

class Solution(object):
    def singleDivisorTriplet(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        counts = {}
        for value in nums:
            counts[value] = counts.get(value, 0) + 1
        values = sorted(counts)

        total = 0
        size = len(values)
        for i in range(size):
            a = values[i]
            for j in range(i, size):
                b = values[j]
                for k in range(j, size):
                    c = values[k]
                    chunk = a + b + c
                    divisors = 0
                    if chunk % a == 0:
                        divisors += 1
                    if chunk % b == 0:
                        divisors += 1
                    if chunk % c == 0:
                        divisors += 1
                    if divisors != 1:
                        continue
                    if a == b:
                        total += 3 * counts[a] * (counts[a] - 1) * counts[c]
                    elif b == c:
                        total += 3 * counts[b] * (counts[b] - 1) * counts[a]
                    else:
                        total += 6 * counts[a] * counts[b] * counts[c]
        return total
