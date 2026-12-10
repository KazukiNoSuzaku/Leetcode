# Author: Kaustav Ghosh
# Problem: Substrings That Begin and End With the Same Letter
# Approach: Pairing up every two positions would be quadratic, so the count is accumulated by asking how many qualifying substrings end at each position in turn. A substring ending at the current character qualifies when it begins at some earlier occurrence of that same character, or at the character itself, so the number of them is simply how many times that letter has appeared so far including now. Keeping a running tally per letter and adding the updated tally at each step therefore totals every qualifying substring in one pass, with the length-one substrings falling out of the same count rather than needing a separate term.

class Solution(object):
    def numberOfSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        from collections import defaultdict
        seen = defaultdict(int)
        total = 0
        for char in s:
            seen[char] += 1
            total += seen[char]
        return total
