# Author: Kaustav Ghosh
# Problem: All Divisions With the Highest Score of a Binary Array
# Approach: A division's score counts the zeros to its left and the ones to its right, and moving the division one place to the right changes it by exactly one in a direction decided by the single element crossing over: a zero crossing from right to left adds one, while a one crossing out of the right side removes one. So the score for every division follows from the score at the far left, which is just the total number of ones, by one sweep updating it element by element. The sweep keeps the best score seen and the positions achieving it, resetting the list whenever a strictly better score appears.

class Solution(object):
    def maxScoreIndices(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        score = sum(nums)
        best = score
        answer = [0]
        for index, value in enumerate(nums):
            if value == 0:
                score += 1
            else:
                score -= 1
            if score > best:
                best = score
                answer = [index + 1]
            elif score == best:
                answer.append(index + 1)
        return answer
