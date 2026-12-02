# Author: Kaustav Ghosh
# Problem: Vowels of All Substrings
# Approach: Rather than visiting substrings, the total is accumulated one character at a time by asking how many substrings each vowel belongs to, since every vowel contributes exactly once per substring containing it. A substring contains the character at a given position precisely when it starts at or before that position and ends at or after it, so the number of such substrings is the count of choices on each side multiplied together. Adding that product for every vowel gives the answer in one pass, and Python's unbounded integers hold the result without the overflow the statement warns about.

class Solution(object):
    def countVowels(self, word):
        """
        :type word: str
        :rtype: int
        """
        VOWELS = set('aeiou')
        total = len(word)
        answer = 0
        for index, char in enumerate(word):
            if char in VOWELS:
                answer += (index + 1) * (total - index)
        return answer
