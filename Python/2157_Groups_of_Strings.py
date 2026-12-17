# Author: Kaustav Ghosh
# Problem: Groups of Strings
# Approach: No letter repeats within a word and the operations ignore order, so a word is entirely described by the set of letters it holds, recorded as a bit pattern; identical patterns are therefore the same word for grouping purposes and are counted together. Two patterns are connected when one becomes the other by adding, removing or replacing a letter, and rather than testing all several hundred replacements per word the replacements are found indirectly: a replacement turns a pattern into another sharing a common pattern one letter smaller, so each word registers its twenty-six or fewer one-letter-smaller patterns and any two words registering the same one are joined. Adding and removing are handled by joining a word directly to any present pattern one letter away. Union-find then yields the number of groups and the largest, counted in words rather than in distinct patterns.

class Solution(object):
    def groupStrings(self, words):
        """
        :type words: List[str]
        :rtype: List[int]
        """
        from collections import Counter
        tallies = Counter()
        for word in words:
            mask = 0
            for letter in word:
                mask |= 1 << (ord(letter) - 97)
            tallies[mask] += 1

        masks = list(tallies)
        index_of = dict((mask, position) for position, mask in enumerate(masks))
        parent = list(range(len(masks)))
        weight = [tallies[mask] for mask in masks]

        def find(node):
            root = node
            while parent[root] != root:
                root = parent[root]
            while parent[node] != root:
                parent[node], node = root, parent[node]
            return root

        def join(one, two):
            left = find(one)
            right = find(two)
            if left != right:
                parent[left] = right
                weight[right] += weight[left]

        shrunk = {}
        for position, mask in enumerate(masks):
            for letter in range(26):
                bit = 1 << letter
                if mask & bit:
                    smaller = mask ^ bit
                    if smaller in index_of:
                        join(position, index_of[smaller])
                    if smaller in shrunk:
                        join(position, shrunk[smaller])
                    else:
                        shrunk[smaller] = position
                else:
                    larger = mask | bit
                    if larger in index_of:
                        join(position, index_of[larger])

        groups = set()
        largest = 0
        for position in range(len(masks)):
            root = find(position)
            groups.add(root)
            if weight[root] > largest:
                largest = weight[root]
        return [len(groups), largest]
