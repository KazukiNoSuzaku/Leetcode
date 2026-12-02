# Author: Kaustav Ghosh
# Problem: Check Whether Two Strings are Almost Equivalent
# Approach: The condition concerns only how often each of the twenty-six letters occurs, not where, so both strings collapse to letter tallies and positions never matter. Comparing the tallies letter by letter and rejecting as soon as any difference exceeds the allowed three settles the question; a letter absent from one string counts as zero there, which the tally lookup supplies without a special case. The scan covers all twenty-six letters rather than just those present, since a letter appearing in only one of the strings is exactly the kind of mismatch being looked for.

class Solution(object):
    def checkAlmostEquivalent(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: bool
        """
        from collections import Counter
        first = Counter(word1)
        second = Counter(word2)
        for code in range(26):
            letter = chr(97 + code)
            if abs(first[letter] - second[letter]) > 3:
                return False
        return True
