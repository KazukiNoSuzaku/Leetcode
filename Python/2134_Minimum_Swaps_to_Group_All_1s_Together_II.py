# Author: Kaustav Ghosh
# Problem: Minimum Swaps to Group All 1's Together II
# Approach: Once gathered, the ones occupy a run exactly as long as there are ones, so the task is to choose which run to gather them into, and each swap moves one outsider in while moving one zero out. That makes the cost of a chosen run simply the number of zeros sitting inside it, so the answer is the fewest zeros any run of that length contains. Because the array wraps around, the runs continue past the end, which is handled by letting the window's right edge advance twice round the array using remainders rather than by copying the array. The window slides one place at a time, adding the entering element and dropping the leaving one, so each candidate run costs constant work.

class Solution(object):
    def minSwaps(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = len(nums)
        ones = sum(nums)
        if ones == 0 or ones == total:
            return 0
        zeros = 0
        for index in range(ones):
            if nums[index] == 0:
                zeros += 1
        fewest = zeros
        for index in range(ones, ones + total):
            if nums[index % total] == 0:
                zeros += 1
            if nums[(index - ones) % total] == 0:
                zeros -= 1
            if zeros < fewest:
                fewest = zeros
        return fewest
