# Author: Kaustav Ghosh
# Problem: Count Elements With Strictly Smaller and Greater Elements
# Approach: An element has something strictly below it exactly when it is above the array's smallest value, and something strictly above it exactly when it is below the array's largest, so both conditions together say simply that the element lies strictly between the two extremes. Finding those two extremes takes one pass each, after which a third pass counts the elements falling strictly inside them. An array whose values are all equal has its extremes coincide and so counts nothing, which the same comparison handles.

class Solution(object):
    def countElements(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        smallest = min(nums)
        largest = max(nums)
        return sum(1 for value in nums if smallest < value < largest)
