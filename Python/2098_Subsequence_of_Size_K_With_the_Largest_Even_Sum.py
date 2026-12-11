# Author: Kaustav Ghosh
# Problem: Subsequence of Size K With the Largest Even Sum
# Approach: Order is irrelevant to a sum, so the obvious start is the chosen number of largest values, and if their total is already even nothing better exists. If it is odd the parity must be flipped, which means swapping exactly one chosen value for one left behind whose parity differs from it, since any such swap changes the number of odd values by one. Only two swaps are worth considering: give up the smallest chosen even value for the largest leftover odd one, or the smallest chosen odd value for the largest leftover even one, because those lose the least and gain the most within each parity. The better of the two is the answer, and if neither swap is available at all then no even total of that size exists.

class Solution(object):
    def largestEvenSum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        nums.sort()
        total = len(nums)
        chosen = nums[total - k:]
        answer = sum(chosen)
        if answer % 2 == 0:
            return answer

        smallest_even = None
        smallest_odd = None
        for value in chosen:
            if value % 2 == 0:
                if smallest_even is None:
                    smallest_even = value
            elif smallest_odd is None:
                smallest_odd = value

        largest_even = None
        largest_odd = None
        for value in nums[:total - k]:
            if value % 2 == 0:
                largest_even = value
            else:
                largest_odd = value

        best = -1
        if smallest_even is not None and largest_odd is not None:
            swapped = answer - smallest_even + largest_odd
            if swapped > best:
                best = swapped
        if smallest_odd is not None and largest_even is not None:
            swapped = answer - smallest_odd + largest_even
            if swapped > best:
                best = swapped
        return best
