# Author: Kaustav Ghosh
# Problem: Minimum Number of Moves to Make Palindrome
# Approach: Working from the outside in, whichever letter already sits at the left end must be matched at the right end, and the cheapest partner is the rightmost copy of that letter, because bringing a nearer copy over would leave the far copy to travel even further later. So the rightmost matching copy is carried to the right end one adjacent swap at a time and both ends close in. The one letter that has no partner is the odd letter of an odd-length string; it is nudged one step right and reconsidered, which walks it to the centre at exactly the cost of the distance it must travel.

class Solution(object):
    def minMovesToMakePalindrome(self, s):
        """
        :type s: str
        :rtype: int
        """
        letters = list(s)
        moves = 0
        left = 0
        right = len(letters) - 1
        while left < right:
            match = right
            while match > left and letters[match] != letters[left]:
                match -= 1
            if match == left:
                letters[left], letters[left + 1] = letters[left + 1], letters[left]
                moves += 1
                continue
            while match < right:
                letters[match], letters[match + 1] = letters[match + 1], letters[match]
                match += 1
                moves += 1
            left += 1
            right -= 1
        return moves
