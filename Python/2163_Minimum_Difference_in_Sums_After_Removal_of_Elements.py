# Author: Kaustav Ghosh
# Problem: Minimum Difference in Sums After Removal of Elements
# Approach: The two kept parts must stay in order, so the arrangement is settled by one boundary: the first part draws its members from before it and the second from after. Each part needs exactly a third of the array's length, so the boundary can only sit between that count and twice it, which is a narrow band of positions. For a given boundary the two sides are independent: the first part wants the smallest achievable total from the prefix and the second the largest from the suffix. Sweeping the boundary rightwards, the prefix grows one element at a time and the smallest total of the required size is maintained by a heap holding the chosen elements with the largest on top, so an arriving element displaces that largest whenever it is smaller. The suffix is handled by the mirror sweep from the right with the comparison inverted, and the answer is the smallest difference across the band.

class Solution(object):
    def minimumDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        import heapq
        third = len(nums) // 3

        smallest_prefix = [0] * (third + 1)
        heap = [-value for value in nums[:third]]
        heapq.heapify(heap)
        running = sum(nums[:third])
        smallest_prefix[0] = running
        for boundary in range(third, 2 * third):
            value = nums[boundary]
            if -heap[0] > value:
                running += value + heap[0]
                heapq.heapreplace(heap, -value)
            smallest_prefix[boundary - third + 1] = running

        largest_suffix = [0] * (third + 1)
        heap = list(nums[2 * third:])
        heapq.heapify(heap)
        running = sum(heap)
        largest_suffix[third] = running
        for boundary in range(2 * third - 1, third - 1, -1):
            value = nums[boundary]
            if heap[0] < value:
                running += value - heap[0]
                heapq.heapreplace(heap, value)
            largest_suffix[boundary - third] = running

        best = None
        for offset in range(third + 1):
            gap = smallest_prefix[offset] - largest_suffix[offset]
            if best is None or gap < best:
                best = gap
        return best
