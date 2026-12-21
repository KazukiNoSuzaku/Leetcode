# Author: Kaustav Ghosh
# Problem: Unique Substrings With Equal Digit Frequency
# Approach: Whether a substring qualifies depends only on how often each of the ten digits occurs inside it, so running counts of every digit up to each position let any substring's ten counts be read as differences in constant time, and the test is that the non-zero ones among them are all the same number. Substrings are counted by content rather than by position, so the qualifying ones are collected in a set, and applying the test before storing anything means only the qualifying substrings are ever built rather than all half a million of them. The set therefore holds as many strings as there are distinct qualifying substrings, which over a thousand-character input stays in the low tens of thousands even for the densest shapes, a two-digit alphabet being the worst of them.

class Solution(object):
    def equalDigitFrequency(self, s):
        """
        :type s: str
        :rtype: int
        """
        total = len(s)
        running = [[0] * 10]
        for char in s:
            nextRow = list(running[-1])
            nextRow[int(char)] += 1
            running.append(nextRow)

        distinct = set()
        for start in range(total):
            opening = running[start]
            for finish in range(start, total):
                closing = running[finish + 1]
                shared = 0
                balanced = True
                for digit in range(10):
                    count = closing[digit] - opening[digit]
                    if count == 0:
                        continue
                    if shared == 0:
                        shared = count
                    elif count != shared:
                        balanced = False
                        break
                if balanced:
                    distinct.add(s[start:finish + 1])
        return len(distinct)
