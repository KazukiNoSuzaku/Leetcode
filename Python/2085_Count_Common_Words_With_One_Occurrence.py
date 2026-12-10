# Author: Kaustav Ghosh
# Problem: Count Common Words With One Occurrence
# Approach: A word qualifies only if it occurs exactly once in each array, which cannot be judged from one array alone, so both are tallied first. Walking the smaller tally and checking each word that occurs once there against the other tally then tests both halves of the condition at once, and because only words occurring once are considered, each qualifying word is examined a single time and no duplicate counting is possible. A word missing from the second array reads as zero occurrences there and is rejected by the same comparison.

class Solution(object):
    def countWords(self, words1, words2):
        """
        :type words1: List[str]
        :type words2: List[str]
        :rtype: int
        """
        from collections import Counter
        first = Counter(words1)
        second = Counter(words2)
        return sum(1 for word, times in first.items()
                   if times == 1 and second[word] == 1)
