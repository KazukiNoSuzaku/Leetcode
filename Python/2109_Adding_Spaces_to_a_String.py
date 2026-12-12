# Author: Kaustav Ghosh
# Problem: Adding Spaces to a String
# Approach: Each given offset says that a space belongs immediately before the character at that offset, and the offsets arrive in increasing order, so the result is the original string cut at exactly those points and rejoined with spaces between the pieces. Taking the pieces as slices between consecutive offsets copies each character once and avoids building the answer character by character, which on a string of a few hundred thousand characters matters. The stretch before the first offset and the stretch after the last are the first and last pieces, so an offset of zero simply produces an empty opening piece and a leading space.

class Solution(object):
    def addSpaces(self, s, spaces):
        """
        :type s: str
        :type spaces: List[int]
        :rtype: str
        """
        pieces = []
        previous = 0
        for offset in spaces:
            pieces.append(s[previous:offset])
            previous = offset
        pieces.append(s[previous:])
        return ' '.join(pieces)
