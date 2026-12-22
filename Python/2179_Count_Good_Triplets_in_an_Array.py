# Author: Kaustav Ghosh
# Problem: Count Good Triplets in an Array
# Approach: Both arrays are permutations of the same values, so relabelling each value by where it sits in the second array turns the first array into a sequence whose increasing triples are exactly the good triplets, since a triple appears in order in both arrays precisely when its relabelled values rise. Counting increasing triples is then done by fixing the middle element: the triples through it are the elements before it that are smaller multiplied by the elements after it that are larger. The first figure comes from a Fenwick tree accumulating the relabelled values as the sequence is scanned, and the second needs no second pass: because the values are a permutation, the number of values below the current one is the value itself, so the larger ones after it are what remain once the smaller ones before it are discounted.

class Solution(object):
    def goodTriplets(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: int
        """
        total = len(nums1)
        where = [0] * total
        for position, value in enumerate(nums2):
            where[value] = position
        relabelled = [where[value] for value in nums1]

        tree = [0] * (total + 1)

        def record(index):
            index += 1
            while index <= total:
                tree[index] += 1
                index += index & -index

        def counted(index):
            index += 1
            running = 0
            while index > 0:
                running += tree[index]
                index -= index & -index
            return running

        answer = 0
        for position, value in enumerate(relabelled):
            smaller_before = counted(value - 1) if value else 0
            larger_after = (total - 1 - position) - (value - smaller_before)
            answer += smaller_before * larger_after
            record(value)
        return answer
