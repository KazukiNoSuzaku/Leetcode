# Author: Kaustav Ghosh
# Problem: Maximum Good People Based on Statements
# Approach: With at most fifteen people there are only a few tens of thousands of ways to label everyone good or bad, so every labelling is examined and the best consistent one wins. A labelling is consistent when every person labelled good has told the truth about everyone they commented on, while people labelled bad constrain nothing at all since their statements may be anything. Checking that person by person and letter by letter would repeat work, so each person's claims are condensed once into two bit patterns, the people they called good and the people they called bad, after which the whole check is two bitwise tests per good person: everyone they vouched for must be labelled good and nobody they accused may be. Labellings that cannot beat the best found so far are skipped before any checking.

class Solution(object):
    def maximumGood(self, statements):
        """
        :type statements: List[List[int]]
        :rtype: int
        """
        total = len(statements)
        vouched = [0] * total
        accused = [0] * total
        for speaker in range(total):
            row = statements[speaker]
            for subject in range(total):
                if row[subject] == 1:
                    vouched[speaker] |= 1 << subject
                elif row[subject] == 0:
                    accused[speaker] |= 1 << subject

        best = 0
        for labelling in range(1 << total):
            count = bin(labelling).count('1')
            if count <= best:
                continue
            remaining = labelling
            consistent = True
            while remaining:
                lowest = remaining & -remaining
                speaker = lowest.bit_length() - 1
                if (vouched[speaker] & ~labelling) or (accused[speaker] & labelling):
                    consistent = False
                    break
                remaining ^= lowest
            if consistent:
                best = count
        return best
