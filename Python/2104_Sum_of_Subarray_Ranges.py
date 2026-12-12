# Author: Kaustav Ghosh
# Problem: Sum of Subarray Ranges
# Approach: Since every subarray's range is its largest value minus its smallest, the whole total splits into the sum of all subarray maxima minus the sum of all subarray minima, and each of those is found by asking how many subarrays each element governs rather than by visiting subarrays. An element is the maximum of exactly the subarrays reaching from just past the nearest larger element on its left to just before the nearest larger element on its right, and a monotonic stack produces both boundaries in one pass: elements are popped as soon as a value arrives that ends their reign, and the span they claim is the product of the distances to the neighbours bracketing them. The minima are counted by the same pass with the comparison reversed, and the tie-breaking is deliberately strict on one side and inclusive on the other so a subarray with repeated extremes is attributed to exactly one of them.

class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = len(nums)

        def governed(largest):
            answer = 0
            stack = []
            for right in range(total + 1):
                while stack:
                    if right == total:
                        ended = True
                    elif largest:
                        ended = nums[stack[-1]] <= nums[right]
                    else:
                        ended = nums[stack[-1]] >= nums[right]
                    if not ended:
                        break
                    middle = stack.pop()
                    left = stack[-1] if stack else -1
                    answer += nums[middle] * (middle - left) * (right - middle)
                stack.append(right)
            return answer

        return governed(True) - governed(False)
