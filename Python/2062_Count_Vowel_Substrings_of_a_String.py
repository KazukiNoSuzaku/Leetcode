# Author: Kaustav Ghosh
# Problem: Count Vowel Substrings of a String
# Approach: A qualifying substring may contain nothing but vowels, so it must lie entirely inside one maximal run of vowels and the runs can be handled one at a time. Within a run, the substrings ending at a given position that contain all five vowels are exactly those starting at or before the earliest of the five vowels' most recent appearances, so remembering where each vowel last occurred is enough to count them all at once. Walking the run once and adding that count whenever all five vowels have been seen totals every qualifying substring, and because only five positions are ever tracked the per-step work is constant.

class Solution(object):
    def countVowelSubstrings(self, word):
        """
        :type word: str
        :rtype: int
        """
        VOWELS = set('aeiou')
        total = len(word)
        found = 0
        start = 0
        while start < total:
            if word[start] not in VOWELS:
                start += 1
                continue
            finish = start
            while finish < total and word[finish] in VOWELS:
                finish += 1
            latest = {}
            for right in range(start, finish):
                latest[word[right]] = right
                if len(latest) == 5:
                    found += min(latest.values()) - start + 1
            start = finish
        return found
