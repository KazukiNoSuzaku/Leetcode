# Author: Kaustav Ghosh
# Problem: Longest Palindrome by Concatenating Two Letter Words
# Approach: In a palindrome built from two-letter pieces, a piece near the front must be mirrored by the reversed piece an equal distance from the back, so the pieces pair off: a word of two different letters pairs only with its reverse, and however many such pairs exist each adds four characters. A word of two identical letters is its own reverse, so two copies pair with each other, while one leftover copy can sit alone in the very middle because it reads the same both ways. Only one such copy can take the middle, so the tally counts the pairs first and adds two at the end if any doubled word had an odd count. Each unordered pair of distinct letters is visited once by only considering the word whose letters are in order.

class Solution(object):
    def longestPalindrome(self, words):
        """
        :type words: List[str]
        :rtype: int
        """
        from collections import Counter
        counts = Counter(words)
        length = 0
        spare = False
        for word, times in counts.items():
            if word[0] == word[1]:
                length += (times // 2) * 4
                if times % 2 == 1:
                    spare = True
            elif word[0] < word[1]:
                mirrored = word[1] + word[0]
                length += min(times, counts[mirrored]) * 4
        if spare:
            length += 2
        return length
