# Author: Kaustav Ghosh
# Problem: Choose Numbers From Two Arrays in Range
# Approach: A range balances when the picks from the first array and the picks from the second add up alike, so the only quantity worth tracking as a range is extended is the running difference between those two totals, and a range is balanced exactly when that difference stands at zero. Walking the positions left to right, the ways of reaching each possible difference with a range ending at the current position come from two places: a range beginning right here, which starts the difference at plus this position's first value or minus its second, and any range ending at the previous position, extended by the same two choices. The differences are bounded by the two arrays' totals, so they are held in one array shifted so that zero sits in the middle, and the count of balanced ranges accumulates the zero entry at every position.

class Solution(object):
    def countSubranges(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: int
        """
        MOD = 10 ** 9 + 7
        total = len(nums1)
        first_sum = sum(nums1)
        second_sum = sum(nums2)
        width = first_sum + second_sum + 1
        middle = second_sum

        previous = [0] * width
        answer = 0
        for index in range(total):
            taken = nums1[index]
            given = nums2[index]
            current = [0] * width
            current[middle + taken] += 1
            current[middle - given] += 1
            for offset in range(width):
                ways = previous[offset]
                if not ways:
                    continue
                raised = offset + taken
                if raised < width:
                    current[raised] = (current[raised] + ways) % MOD
                lowered = offset - given
                if lowered >= 0:
                    current[lowered] = (current[lowered] + ways) % MOD
            answer = (answer + current[middle]) % MOD
            previous = current
        return answer
