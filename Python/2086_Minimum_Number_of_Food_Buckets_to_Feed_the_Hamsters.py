# Author: Kaustav Ghosh
# Problem: Minimum Number of Food Buckets to Feed the Hamsters
# Approach: Each hamster needs a bucket immediately to its left or right, so the hamsters are handled left to right and one already standing to the left settles the matter without spending anything. Otherwise a bucket must be placed, and placing it on the right is always at least as good as on the left: a bucket to the right may also serve the next hamster two places along, whereas one to the left can only ever serve the hamster just dealt with. So the right side is taken when it is empty and the left side only as a fallback, and a hamster hemmed in on both sides makes the whole arrangement impossible. Marking placed buckets in a working copy of the row is what lets the next hamster see them.

class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        cells = list(hamsters)
        total = len(cells)
        buckets = 0
        for index in range(total):
            if cells[index] != 'H':
                continue
            if index > 0 and cells[index - 1] == 'B':
                continue
            if index + 1 < total and cells[index + 1] == '.':
                cells[index + 1] = 'B'
                buckets += 1
            elif index > 0 and cells[index - 1] == '.':
                cells[index - 1] = 'B'
                buckets += 1
            else:
                return -1
        return buckets
