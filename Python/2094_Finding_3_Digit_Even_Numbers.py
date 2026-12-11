# Author: Kaustav Ghosh
# Problem: Finding 3-Digit Even Numbers
# Approach: There are only a few hundred three-digit even numbers without a leading zero, so rather than arranging the given digits the candidates are walked in increasing order and each is tested for being buildable. A candidate is buildable when, for every digit it uses, the supply holds at least as many copies as the candidate needs, which a tally of the supply answers directly and which is what correctly allows a repeated digit only as often as it was given. Stepping through the candidates two at a time keeps them even, starting at the smallest three-digit value rules out a leading zero, and walking upward means the results come out sorted with no duplicates.

class Solution(object):
    def findEvenNumbers(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        from collections import Counter
        supply = Counter(digits)
        answer = []
        for value in range(100, 1000, 2):
            needed = Counter(int(char) for char in str(value))
            if all(supply[digit] >= count for digit, count in needed.items()):
                answer.append(value)
        return answer
