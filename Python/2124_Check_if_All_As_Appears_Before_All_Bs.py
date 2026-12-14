# Author: Kaustav Ghosh
# Problem: Check if All A's Appears Before All B's
# Approach: Every letter of one kind preceding every letter of the other kind is the same as never finding the first kind immediately after the second anywhere in the string, since a single such adjacency would place one of them out of order and, conversely, any out-of-order pair forces such an adjacency somewhere between them. So the whole question reduces to whether that two-character sequence occurs at all, which the string itself can answer without any scanning written by hand.

class Solution(object):
    def checkString(self, s):
        """
        :type s: str
        :rtype: bool
        """
        return 'ba' not in s
