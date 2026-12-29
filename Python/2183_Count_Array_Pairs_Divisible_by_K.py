# Author: Kaustav Ghosh
# Problem: Count Array Pairs Divisible by K
# Approach: Whether a product divides evenly by the given number depends only on how much of that number each factor already supplies, which is captured exactly by the greatest common divisor of the value with it; anything beyond that divisor is irrelevant to the test. Reducing every element to that divisor collapses the array onto the divisors of the given number, of which there are at most a few dozen even at the largest allowed size, so the pairs can be counted by walking pairs of divisor classes rather than pairs of elements. A pair of classes contributes when their product divides evenly, with the two counts multiplied for distinct classes and the usual pair count within a single class.

class Solution(object):
    def countPairs(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        from collections import Counter

        def greatest_common(left, right):
            while right:
                left, right = right, left % right
            return left

        classes = Counter(greatest_common(value, k) for value in nums)
        divisors = sorted(classes)
        answer = 0
        for position, first in enumerate(divisors):
            for second in divisors[position:]:
                if (first * second) % k:
                    continue
                if first == second:
                    answer += classes[first] * (classes[first] - 1) // 2
                else:
                    answer += classes[first] * classes[second]
        return answer
