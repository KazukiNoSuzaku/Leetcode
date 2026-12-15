# Author: Kaustav Ghosh
# Problem: Check if Every Row and Column Contains All Numbers
# Approach: With values guaranteed to lie between one and the matrix's size, a row holds every one of those values exactly when it holds that many distinct values, since there is no room for a duplicate without a value going missing. So each row is reduced to the set of its entries and its size compared against the matrix's side, and the same test is applied to each column after reading it out. Any row or column failing the test settles the answer immediately.

class Solution(object):
    def checkValid(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: bool
        """
        side = len(matrix)
        for row in matrix:
            if len(set(row)) != side:
                return False
        for column in range(side):
            seen = set(matrix[index][column] for index in range(side))
            if len(seen) != side:
                return False
        return True
