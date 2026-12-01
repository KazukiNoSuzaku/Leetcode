# Author: Kaustav Ghosh
# Problem: Check if an Original String Exists Given Two Encoded Strings
# Approach: Both encodings describe the same original left to right, so they can be consumed in step, and the only thing that needs remembering besides the two read positions is how many characters one side has already committed to that the other has not yet accounted for. When neither side is ahead, two letters must agree outright, while a digit run lets one side claim some number of unknown characters and move ahead by that much. When one side is ahead, the other must catch up, spending a letter to close the gap by one or a number to close it by that much, and a run of digits can be read as several consecutive numbers because each step reads only one of them and the gap handling then reads the next. Success is both strings exhausted with neither side ahead, and since every step advances a position the search terminates and memoising on the position pair and the gap keeps it small.

class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        length1 = len(s1)
        length2 = len(s2)

        def readings(text, index):
            """every count readable from one replacement starting here, one to three digits"""
            found = []
            value = 0
            cursor = index
            while cursor < len(text) and cursor - index < 3 and text[cursor].isdigit():
                value = value * 10 + int(text[cursor])
                cursor += 1
                found.append((cursor, value))
            return found

        memo = {}

        def solve(first, second, ahead):
            key = (first, second, ahead)
            if key in memo:
                return memo[key]
            result = False
            if ahead == 0:
                if first == length1 and second == length2:
                    result = True
                elif first < length1 and s1[first].isdigit():
                    for moved, value in readings(s1, first):
                        if solve(moved, second, value):
                            result = True
                            break
                elif second < length2 and s2[second].isdigit():
                    for moved, value in readings(s2, second):
                        if solve(first, moved, -value):
                            result = True
                            break
                elif (first < length1 and second < length2
                        and s1[first] == s2[second]):
                    result = solve(first + 1, second + 1, 0)
            elif ahead > 0:
                if second < length2:
                    if s2[second].isdigit():
                        for moved, value in readings(s2, second):
                            if solve(first, moved, ahead - value):
                                result = True
                                break
                    else:
                        result = solve(first, second + 1, ahead - 1)
            else:
                if first < length1:
                    if s1[first].isdigit():
                        for moved, value in readings(s1, first):
                            if solve(moved, second, ahead + value):
                                result = True
                                break
                    else:
                        result = solve(first + 1, second, ahead + 1)
            memo[key] = result
            return result

        return solve(0, 0, 0)
