# Author: Kaustav Ghosh
# Problem: Number of Equal Count Substrings
# Approach: If a substring qualifies then every letter it contains appears exactly the required number of times, so its length is that number multiplied by how many distinct letters it holds, and that multiplier can only run from one to twenty-six. Fixing it fixes the window length, which turns each case into a single sliding window over the string. The window is accepted when the number of letters appearing exactly the required number of times equals the multiplier, and that test is sufficient on its own: those letters already account for the entire window length, so no other letter can be present. A tally of letter frequencies plus a running count of how many letters currently sit exactly on the required frequency keeps each slide constant, with the count adjusted as frequencies cross the threshold from either side.

class Solution(object):
    def equalCountSubstrings(self, s, count):
        """
        :type s: str
        :type count: int
        :rtype: int
        """
        total = len(s)
        found = 0
        for kinds in range(1, 27):
            width = kinds * count
            if width > total:
                break
            frequency = [0] * 26
            on_target = 0
            for right in range(total):
                entering = ord(s[right]) - 97
                frequency[entering] += 1
                if frequency[entering] == count:
                    on_target += 1
                elif frequency[entering] == count + 1:
                    on_target -= 1
                if right >= width:
                    leaving = ord(s[right - width]) - 97
                    frequency[leaving] -= 1
                    if frequency[leaving] == count:
                        on_target += 1
                    elif frequency[leaving] == count - 1:
                        on_target -= 1
                if right >= width - 1 and on_target == kinds:
                    found += 1
        return found
