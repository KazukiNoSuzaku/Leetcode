# Author: Kaustav Ghosh
# Problem: Maximize the Topmost Element After K Moves
# Approach: A move either discards the top element or puts back any element discarded so far, and since the element put back is chosen freely the last move can place whichever discarded element is largest, with no parity to worry about: discarding k minus one elements and then restoring the best of them uses exactly k moves. So the reachable tops are the first k minus one elements, capped by the pile length, together with the element originally at index k when all k moves are discards and the pile is that long. One move is the exception, because nothing has been discarded yet and the only legal move is a discard, which exposes the second element. A pile of one element is the only pile that can be emptied, and it alternates between present and absent, so an odd number of moves always leaves it empty.

class Solution(object):
    def maximumTop(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        size = len(nums)
        if k == 0:
            return nums[0]
        if size == 1:
            return -1 if k % 2 else nums[0]
        if k == 1:
            return nums[1]

        reachable = k - 1 if k - 1 < size else size
        best = max(nums[:reachable])
        if k < size and nums[k] > best:
            best = nums[k]
        return best
