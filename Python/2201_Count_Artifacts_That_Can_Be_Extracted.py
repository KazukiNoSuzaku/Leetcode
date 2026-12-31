# Author: Kaustav Ghosh
# Problem: Count Artifacts That Can Be Extracted
# Approach: An artifact comes out only when every cell it occupies has been dug, so the excavated cells go into a set for constant-time lookup and each artifact is checked by walking its own rectangle. The grid can be enormous but an artifact spans at most two rows and two columns, so a rectangle is at most four cells and the whole check costs a constant per artifact, never touching the undug parts of the grid at all.

class Solution(object):
    def digArtifacts(self, n, artifacts, dig):
        """
        :type n: int
        :type artifacts: List[List[int]]
        :type dig: List[List[int]]
        :rtype: int
        """
        dug = set()
        for row, column in dig:
            dug.add(row * n + column)

        extracted = 0
        for top, left, bottom, right in artifacts:
            whole = True
            for row in range(top, bottom + 1):
                for column in range(left, right + 1):
                    if row * n + column not in dug:
                        whole = False
                        break
                if not whole:
                    break
            if whole:
                extracted += 1
        return extracted
