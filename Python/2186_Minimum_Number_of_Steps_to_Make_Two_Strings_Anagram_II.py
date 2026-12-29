# Author: Kaustav Ghosh
# Problem: Minimum Number of Steps to Make Two Strings Anagram II
# Approach: Letters may only be appended, never removed or moved, so the two strings end up anagrams exactly when every letter reaches the larger of its two counts, and the cheapest way there is to append precisely the shortfall on each side. That makes the total the sum over the alphabet of the absolute difference between the two counts, since whichever string holds fewer of a letter must receive the difference and the other receives none for that letter. Tallying both strings once and adding those differences settles it without constructing anything.

class Solution(object):
    def minSteps(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: int
        """
        from collections import Counter
        first = Counter(s)
        second = Counter(t)
        return sum(abs(first[chr(97 + code)] - second[chr(97 + code)])
                   for code in range(26))
