# Author: Kaustav Ghosh
# Problem: Find Substring With Given Hash Value
# Approach: The hash weights a character by the power raised to its offset within the window, so the weights grow towards the window's right end, which means sliding the window rightwards would require dividing by the power and that is not available under a modulus in general. Sliding leftwards instead needs only multiplication: dropping the window's last character removes it multiplied by the highest power, and the rest shifts up one place, so the new hash is the entering character plus the power times what remains. So the rightmost window's hash is computed directly and the window then walks left one place at a time in constant work. Because the walk moves leftwards, every match overwrites the previous one and the last recorded is the leftmost, which is the answer asked for.

class Solution(object):
    def subStrHash(self, s, power, modulo, k, hashValue):
        """
        :type s: str
        :type power: int
        :type modulo: int
        :type k: int
        :type hashValue: int
        :rtype: str
        """
        total = len(s)
        highest = pow(power, k - 1, modulo)

        running = 0
        for offset in range(k):
            running = (running + (ord(s[total - k + offset]) - 96)
                       * pow(power, offset, modulo)) % modulo
        found = total - k if running == hashValue else -1

        for start in range(total - k - 1, -1, -1):
            leaving = ord(s[start + k]) - 96
            entering = ord(s[start]) - 96
            running = (entering + power * ((running - leaving * highest) % modulo)) % modulo
            if running == hashValue:
                found = start
        return s[found:found + k]
