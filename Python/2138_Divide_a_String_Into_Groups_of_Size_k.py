# Author: Kaustav Ghosh
# Problem: Divide a String Into Groups of Size k
# Approach: The groups are consecutive stretches of fixed length, so the only complication is the final group when the length does not divide evenly, and that is settled before slicing rather than afterwards: the string is padded with the filler character up to the next multiple of the group size, after which every group is a clean slice. The padding amount is the shortfall of the length against that multiple, which is zero when the division is already exact, so the same code covers both cases without a special final group.

class Solution(object):
    def divideString(self, s, k, fill):
        """
        :type s: str
        :type k: int
        :type fill: str
        :rtype: List[str]
        """
        shortfall = (-len(s)) % k
        padded = s + fill * shortfall
        return [padded[start:start + k] for start in range(0, len(padded), k)]
