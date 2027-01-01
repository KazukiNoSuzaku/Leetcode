# Author: Kaustav Ghosh
# Problem: Find Palindrome With Fixed Length
# Approach: A palindrome of a fixed length is completely determined by its first half, including the middle digit when the length is odd, since the rest is that half mirrored. Ordering palindromes by value is the same as ordering those halves by value, and the halves run over exactly the numbers with that many digits, so the kth palindrome comes from the kth such number: the smallest half plus k minus one. A query beyond the last half has no answer, and otherwise the palindrome is built by appending the reversed half, dropping its middle digit when the length is odd.

class Solution(object):
    def kthPalindrome(self, queries, intLength):
        """
        :type queries: List[int]
        :type intLength: int
        :rtype: List[int]
        """
        half_length = (intLength + 1) // 2
        smallest = 10 ** (half_length - 1)
        available = 9 * smallest

        answer = []
        for query in queries:
            if query > available:
                answer.append(-1)
                continue
            half = str(smallest + query - 1)
            tail = half[::-1] if intLength % 2 == 0 else half[-2::-1]
            answer.append(int(half + tail))
        return answer
