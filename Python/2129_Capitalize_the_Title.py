# Author: Kaustav Ghosh
# Problem: Capitalize the Title
# Approach: The words are separated by single spaces with none at either end, so splitting on whitespace recovers them exactly and rejoining with a single space restores the layout. Each word is then treated on its own by its length alone: a word of one or two letters is written entirely in lower case, and any longer word has its first letter raised and the rest lowered, which the string's own capitalisation routine does in one step since it also lowers everything after the first character. That handles words arriving in any mixture of cases without inspecting individual letters.

class Solution(object):
    def capitalizeTitle(self, title):
        """
        :type title: str
        :rtype: str
        """
        words = []
        for word in title.split():
            if len(word) <= 2:
                words.append(word.lower())
            else:
                words.append(word.capitalize())
        return ' '.join(words)
