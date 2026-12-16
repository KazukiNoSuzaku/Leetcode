# Author: Kaustav Ghosh
# Problem: Rearrange Array Elements by Sign
# Approach: The signs must alternate starting with a positive, so the positive values land on the even positions and the negative values on the odd ones, and since the relative order within each sign must be preserved the assignment is completely determined: the first positive goes to position zero, the second to position two, and so on, with the negatives filling the odd positions the same way. One pass over the array therefore places each value directly, using two separate write positions that each advance by two, so nothing needs sorting or partitioning beforehand. The equal counts of each sign guarantee both sequences of positions are filled exactly.

class Solution(object):
    def rearrangeArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        answer = [0] * len(nums)
        positive = 0
        negative = 1
        for value in nums:
            if value > 0:
                answer[positive] = value
                positive += 2
            else:
                answer[negative] = value
                negative += 2
        return answer
