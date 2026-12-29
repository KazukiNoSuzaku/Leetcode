# Author: Kaustav Ghosh
# Problem: Counting Words With a Given Prefix
# Approach: A word qualifies when the given string appears at its very start, which the string's own prefix test answers directly and which also handles a prefix longer than the word by reporting no match rather than reading past the end. Counting the qualifying words is therefore one pass with that test applied to each, and no comparison of lengths or manual character walking is needed.

class Solution(object):
    def prefixCount(self, words, pref):
        """
        :type words: List[str]
        :type pref: str
        :rtype: int
        """
        return sum(1 for word in words if word.startswith(pref))
