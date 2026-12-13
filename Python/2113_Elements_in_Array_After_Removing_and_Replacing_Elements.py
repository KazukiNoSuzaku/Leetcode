# Author: Kaustav Ghosh
# Problem: Elements in Array After Removing and Replacing Elements
# Approach: The array empties over as many minutes as it has elements and refills over the same number again, so the whole process repeats on a cycle of twice the length and any minute can be reduced into that cycle before anything else. Inside the cycle there is no need to rebuild the array: during the emptying half the array is the original with some leading elements already dropped, so a surviving position maps straight back to the original shifted by the number of minutes elapsed; during the refilling half the array is a prefix of the original, so a surviving position maps to itself. The single moment between the halves leaves the array empty, which falls through to the unanswerable case along with any position beyond the current length.

class Solution(object):
    def elementInNums(self, nums, queries):
        """
        :type nums: List[int]
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        total = len(nums)
        answer = []
        for moment, position in queries:
            moment %= 2 * total
            if moment < total and position < total - moment:
                answer.append(nums[position + moment])
            elif moment > total and position < moment - total:
                answer.append(nums[position])
            else:
                answer.append(-1)
        return answer
