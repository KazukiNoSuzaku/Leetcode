# Author: Kaustav Ghosh
# Problem: Replace Non-Coprime Numbers in Array
# Approach: Merging a pair replaces it with their least common multiple, whose prime factors are the union of theirs, so a merge can only create new shared factors with the element to its left and never with anything further right than the next element. That makes a stack the right structure: each number is pushed, and while it shares a factor with the number beneath it the two are merged into their least common multiple and the check repeats downward. Since the problem states the result is unique, no ordering of merges needs to be explored.

class Solution(object):
    def replaceNonCoprimes(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        stack = []
        for value in nums:
            while stack:
                shared = gcd(stack[-1], value)
                if shared == 1:
                    break
                value = stack.pop() // shared * value
            stack.append(value)
        return stack
