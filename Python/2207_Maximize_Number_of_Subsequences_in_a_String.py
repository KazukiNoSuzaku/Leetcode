# Author: Kaustav Ghosh
# Problem: Maximize Number of Subsequences in a String
# Approach: The pattern is two characters, so a matching subsequence is a first character somewhere before a second character, and inserting one copy of the pattern's first character is best done at the very front where it precedes every existing second character, while inserting the second character is best at the very back where every existing first character precedes it. That makes the two candidate gains simply the number of second characters already present and the number of first characters already present, so one scan counts the existing matches along with both totals and the answer is the matches plus the larger gain. A pattern of two equal characters needs no special case, since both gains are then the same count.

class Solution(object):
    def maximumSubsequenceCount(self, text, pattern):
        """
        :type text: str
        :type pattern: str
        :rtype: int
        """
        first, second = pattern[0], pattern[1]
        firsts = 0
        seconds = 0
        matches = 0
        for letter in text:
            if letter == second:
                matches += firsts
                seconds += 1
            if letter == first:
                firsts += 1
        return matches + (firsts if firsts > seconds else seconds)
