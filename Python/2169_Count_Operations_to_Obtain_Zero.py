# Author: Kaustav Ghosh
# Problem: Count Operations to Obtain Zero
# Approach: The process repeatedly takes the smaller number away from the larger, which is the subtractive form of finding a greatest common divisor, so a long run of identical subtractions can be collapsed: subtracting the smaller from the larger until the larger drops below it happens exactly as many times as the quotient of the two, and what remains is the remainder. Replacing each run with one division therefore counts the same operations while taking only as many steps as the Euclidean algorithm, which matters because the numbers can be a hundred thousand apart. The loop ends as soon as either number reaches zero, which also covers a zero given at the outset.

class Solution(object):
    def countOperations(self, num1, num2):
        """
        :type num1: int
        :type num2: int
        :rtype: int
        """
        operations = 0
        while num1 and num2:
            if num1 >= num2:
                operations += num1 // num2
                num1 %= num2
            else:
                operations += num2 // num1
                num2 %= num1
        return operations
