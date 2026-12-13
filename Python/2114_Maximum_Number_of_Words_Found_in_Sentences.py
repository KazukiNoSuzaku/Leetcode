# Author: Kaustav Ghosh
# Problem: Maximum Number of Words Found in Sentences
# Approach: Each sentence has no leading or trailing spaces and separates its words with exactly one space, so the number of words is always one more than the number of spaces and no splitting or tokenising is needed. Counting the spaces in a sentence is a single scan handled by the string itself, so the answer is the largest such count across the sentences, plus one.

class Solution(object):
    def mostWordsFound(self, sentences):
        """
        :type sentences: List[str]
        :rtype: int
        """
        return max(sentence.count(' ') for sentence in sentences) + 1
