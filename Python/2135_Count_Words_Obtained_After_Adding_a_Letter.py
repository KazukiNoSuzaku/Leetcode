# Author: Kaustav Ghosh
# Problem: Count Words Obtained After Adding a Letter
# Approach: Because the letters may be rearranged afterwards and no letter repeats within a word, a word carries no information beyond which letters it contains, so each is reduced to a set of letters recorded as a bitmask. The conversion adds one letter not already present, which on the masks means setting exactly one clear bit, so a target is reachable precisely when removing one of its own letters leaves a mask belonging to some starting word. Holding the starting masks in a set makes each of those at most twenty-six checks a direct lookup, and a target is counted once as soon as any of its letters can be the added one.

class Solution(object):
    def wordCount(self, startWords, targetWords):
        """
        :type startWords: List[str]
        :type targetWords: List[str]
        :rtype: int
        """
        available = set()
        for word in startWords:
            mask = 0
            for letter in word:
                mask |= 1 << (ord(letter) - 97)
            available.add(mask)

        reachable = 0
        for word in targetWords:
            mask = 0
            for letter in word:
                mask |= 1 << (ord(letter) - 97)
            for letter in word:
                if mask ^ (1 << (ord(letter) - 97)) in available:
                    reachable += 1
                    break
        return reachable
