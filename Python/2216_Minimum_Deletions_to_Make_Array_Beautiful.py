# Author: Kaustav Ghosh
# Problem: Minimum Deletions to Make Array Beautiful
# Approach: Deleting an element shifts everything after it, so the array is scanned once while tracking how many elements have been kept, which is what decides whether the next kept element opens a pair or closes one. An element that would close a pair by repeating the element that opened it has to go, and deleting that element rather than the one before it is never worse, because the opener is already paired up as cheaply as possible and removing it would only shift the same problem rightward. After the scan an odd number of kept elements leaves a dangling opener, which costs one more deletion since the length must be even.

class Solution(object):
    def minDeletion(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        deletions = 0
        kept = 0
        opener = None
        for value in nums:
            if kept % 2 and value == opener:
                deletions += 1
                continue
            opener = value
            kept += 1
        if kept % 2:
            deletions += 1
        return deletions
