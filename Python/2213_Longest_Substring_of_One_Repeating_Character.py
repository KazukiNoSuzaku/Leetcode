# Author: Kaustav Ghosh
# Problem: Longest Substring of One Repeating Character
# Approach: A single character change can lengthen or split runs far from the edit, so the longest run has to be recomputed rather than patched, but it is recoverable from partial answers: for any stretch of the string it is enough to know its longest run, the run touching its left edge, the run touching its right edge, and the characters at those two edges. Two neighbouring stretches then combine in constant time, since the only run not already accounted for is the one straddling their junction, which exists when the adjoining characters agree and has the length of the left stretch's trailing run plus the right stretch's leading run. Those quantities are held in a segment tree over the string, so a change rewrites one leaf and recombines the stretches on the path up to the root, where the answer for the whole string sits; the tree is stored as flat lists and the combination is written out inline along that path, because the cost is dominated by doing it once per level for every query.

class Solution(object):
    def longestRepeating(self, s, queryCharacters, queryIndices):
        """
        :type s: str
        :type queryCharacters: str
        :type queryIndices: List[int]
        :rtype: List[int]
        """
        length = len(s)
        size = 1
        while size < length:
            size *= 2

        span = [0] * (2 * size)       # how many real characters the node covers
        prefix = [0] * (2 * size)     # length of the run touching the left edge
        suffix = [0] * (2 * size)     # length of the run touching the right edge
        best = [0] * (2 * size)       # longest run anywhere inside the node
        head = [-1] * (2 * size)      # character at the left edge
        tail = [-1] * (2 * size)      # character at the right edge

        for index in range(length):
            leaf = size + index
            letter = ord(s[index])
            span[leaf] = prefix[leaf] = suffix[leaf] = best[leaf] = 1
            head[leaf] = tail[leaf] = letter

        for node in range(size - 1, 0, -1):
            left = 2 * node
            right = left + 1
            if span[right] == 0:
                span[node] = span[left]
                prefix[node] = prefix[left]
                suffix[node] = suffix[left]
                best[node] = best[left]
                head[node] = head[left]
                tail[node] = tail[left]
                continue
            joined = suffix[left] + prefix[right] if tail[left] == head[right] else 0
            span[node] = span[left] + span[right]
            prefix[node] = prefix[left] + (prefix[right] if prefix[left] == span[left]
                                           and tail[left] == head[right] else 0)
            suffix[node] = suffix[right] + (suffix[left] if suffix[right] == span[right]
                                            and tail[left] == head[right] else 0)
            widest = best[left] if best[left] > best[right] else best[right]
            best[node] = joined if joined > widest else widest
            head[node] = head[left]
            tail[node] = tail[right]

        answer = []
        for query in range(len(queryIndices)):
            leaf = size + queryIndices[query]
            letter = ord(queryCharacters[query])
            head[leaf] = tail[leaf] = letter
            node = leaf >> 1
            while node:
                left = 2 * node
                right = left + 1
                if span[right] == 0:
                    span[node] = span[left]
                    prefix[node] = prefix[left]
                    suffix[node] = suffix[left]
                    best[node] = best[left]
                    head[node] = head[left]
                    tail[node] = tail[left]
                else:
                    touching = tail[left] == head[right]
                    joined = suffix[left] + prefix[right] if touching else 0
                    span[node] = span[left] + span[right]
                    prefix[node] = prefix[left] + (prefix[right] if touching
                                                   and prefix[left] == span[left] else 0)
                    suffix[node] = suffix[right] + (suffix[left] if touching
                                                    and suffix[right] == span[right] else 0)
                    widest = best[left] if best[left] > best[right] else best[right]
                    best[node] = joined if joined > widest else widest
                    head[node] = head[left]
                    tail[node] = tail[right]
                node >>= 1
            answer.append(best[1])
        return answer
