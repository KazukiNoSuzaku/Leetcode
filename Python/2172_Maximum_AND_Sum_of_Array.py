# Author: Kaustav Ghosh
# Problem: Maximum AND Sum of Array
# Approach: Each slot takes at most two numbers, so doubling the slots into a row of places with two places per slot turns the task into choosing, for every number in turn, one still-empty place. The numbers are assigned in a fixed order, which means the set of occupied places also says how many numbers have been placed, so the state needs nothing beyond that set: the count of occupied places is exactly the index of the number to assign next. Working over those sets, each one offers the best total reachable after filling it, and extending it by any free place adds that number combined with the slot the place belongs to. With at most nine slots the row holds eighteen places, a quarter of a million sets in all, and the answer is the best total once every number has been placed.

class Solution(object):
    def maximumANDSum(self, nums, numSlots):
        """
        :type nums: List[int]
        :type numSlots: int
        :rtype: int
        """
        places = 2 * numSlots
        count = len(nums)
        best = [0] * (1 << places)
        answer = 0
        for taken in range(1 << places):
            placed = bin(taken).count('1')
            if placed >= count:
                if best[taken] > answer:
                    answer = best[taken]
                continue
            value = nums[placed]
            reached = best[taken]
            for place in range(places):
                bit = 1 << place
                if taken & bit:
                    continue
                gained = reached + (value & (place // 2 + 1))
                following = taken | bit
                if gained > best[following]:
                    best[following] = gained
        return answer
