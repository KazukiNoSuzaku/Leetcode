# Author: Kaustav Ghosh
# Problem: Sort Even and Odd Indices Independently
# Approach: The two halves never interact, so the values sitting at even positions and those at odd positions are pulled out as separate lists, sorted in their own directions, and written back to the positions they came from. Sorting the even-position values upwards and the odd-position values downwards is what the statement asks, and writing them back by stepping two at a time keeps every value on a position of the same parity it started on. The lengths of the two lists differ by at most one, which the separate write loops handle without any special case.

class Solution(object):
    def sortEvenOdd(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        evens = sorted(nums[0::2])
        odds = sorted(nums[1::2], reverse=True)
        answer = list(nums)
        answer[0::2] = evens
        answer[1::2] = odds
        return answer
