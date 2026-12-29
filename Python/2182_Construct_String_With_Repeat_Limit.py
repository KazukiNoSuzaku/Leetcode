# Author: Kaustav Ghosh
# Problem: Construct String With Repeat Limit
# Approach: The largest string puts the biggest available letter as far forward as possible, so the construction is greedy: emit the largest remaining letter up to the allowed run length, and if that letter still has copies left, break the run with exactly one copy of the next largest letter still available before returning to it. Using only one separator keeps the big letter coming back as soon as the rule permits, which is what maximises the result; using a larger separator or a smaller letter than necessary would both make the string smaller. When no smaller letter remains to break a run, the remaining copies of the current letter can never be placed and the construction stops there, which is why the answer may not use every character.

class Solution(object):
    def repeatLimitedString(self, s, repeatLimit):
        """
        :type s: str
        :type repeatLimit: int
        :rtype: str
        """
        from collections import Counter
        counts = Counter(s)
        letters = sorted(counts, reverse=True)
        pieces = []
        index = 0
        while index < len(letters):
            letter = letters[index]
            if counts[letter] == 0:
                index += 1
                continue
            take = counts[letter]
            if take > repeatLimit:
                take = repeatLimit
            pieces.append(letter * take)
            counts[letter] -= take
            if counts[letter] == 0:
                index += 1
                continue
            following = index + 1
            while following < len(letters) and counts[letters[following]] == 0:
                following += 1
            if following == len(letters):
                break
            pieces.append(letters[following])
            counts[letters[following]] -= 1
        return ''.join(pieces)
