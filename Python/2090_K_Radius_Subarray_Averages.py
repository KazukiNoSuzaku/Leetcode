# Author: Kaustav Ghosh
# Problem: K Radius Subarray Averages
# Approach: A position has an answer only when the full window of the given radius fits inside the array on both sides, so positions nearer either end than the radius are settled as unanswerable immediately, which also covers a radius so large that no position qualifies. For the rest, the window is the same width everywhere and slides by one each step, so a running total of the array lets each window's sum be read off as the difference of two prefix totals and the average is that divided by the window's width using integer division, as the statement requires. One pass builds the totals and one pass fills the answers.

class Solution(object):
    def getAverages(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        total = len(nums)
        answer = [-1] * total
        width = 2 * k + 1
        if width > total:
            return answer
        running = [0] * (total + 1)
        for index in range(total):
            running[index + 1] = running[index] + nums[index]
        for centre in range(k, total - k):
            window = running[centre + k + 1] - running[centre - k]
            answer[centre] = window // width
        return answer
