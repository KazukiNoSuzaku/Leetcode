# Author: Kaustav Ghosh
# Problem: Sum of k-Mirror Numbers
# Approach: Numbers that read the same in base ten are far rarer than numbers in general, so they are produced directly rather than filtered for: choosing the first half of the digits and mirroring it yields every such number, and sweeping the half upward within each length and then lengthening gives them in increasing order. Each candidate is then converted to the other base by repeated division and its digits checked for symmetry, and the first however many that pass are added up. Generating from the half rather than testing every integer is what keeps the search small, since only a few thousand candidates need examining even when the answers run into the tens of millions.

class Solution(object):
    def kMirror(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: int
        """
        def mirrored_in(value, base):
            digits = []
            while value:
                digits.append(value % base)
                value //= base
            return digits == digits[::-1]

        total = 0
        found = 0
        length = 1
        while found < n:
            half = (length + 1) // 2
            for prefix in range(10 ** (half - 1), 10 ** half):
                text = str(prefix)
                if length % 2 == 1:
                    candidate = int(text + text[-2::-1])
                else:
                    candidate = int(text + text[::-1])
                if mirrored_in(candidate, k):
                    total += candidate
                    found += 1
                    if found == n:
                        break
            length += 1
        return total
