# Author: Kaustav Ghosh
# Problem: Find First Palindromic String in the Array
# Approach: The array is scanned in order and the first word that reads the same backwards is returned at once, which is what makes it the first rather than merely some palindrome. Testing a word is a comparison against its own reversal, which is exact and needs no index arithmetic or midpoint handling, and single-character words pass it naturally. If the scan finishes without a match then no word qualifies, which the statement asks to report as the empty string.

class Solution(object):
    def firstPalindrome(self, words):
        """
        :type words: List[str]
        :rtype: str
        """
        for word in words:
            if word == word[::-1]:
                return word
        return ''
