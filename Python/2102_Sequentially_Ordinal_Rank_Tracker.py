# Author: Kaustav Ghosh
# Problem: Sequentially Ordinal Rank Tracker
# Approach: Each query asks for the next rank down the list, so if the locations are kept permanently sorted best first then the answer to the query after some number of earlier ones is simply the entry at that offset, and a counter of how many have been asked is all the extra state needed. Sorting best first means ordering by descending score with the name breaking ties the other way, which a key of the negated score paired with the name achieves directly, so a plain ascending order is already the ranking wanted. A location added later slides into its rightful place by binary search, which automatically pushes a previously lower-ranked entry past the offset if the newcomer outranks it, so the sequence of answers stays correct without revisiting anything already returned.

import bisect


class SORTracker(object):

    def __init__(self):
        self.ranked = []
        self.asked = 0

    def add(self, name, score):
        """
        :type name: str
        :type score: int
        :rtype: None
        """
        bisect.insort(self.ranked, (-score, name))

    def get(self):
        """
        :rtype: str
        """
        name = self.ranked[self.asked][1]
        self.asked += 1
        return name


# Your SORTracker object will be instantiated and called as such:
# obj = SORTracker()
# obj.add(name,score)
# param_2 = obj.get()
