# Author: Kaustav Ghosh
# Problem: Process Restricted Friend Requests
# Approach: Friendship spreads transitively, so the people split into groups that are entirely friends with one another, which union-find maintains. A request is only a problem if joining the two groups would place some restricted pair together, and since a restriction is violated exactly when its two people end up in the same group, the test is to check every restriction against the two groups about to merge: the request is refused if one of the restricted pair sits in one group and the other in the other. Requests between people already in the same group are accepted outright, since nothing changes. The groups are only joined once a request survives every restriction, so a refused request leaves the structure untouched.

class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        """
        :type n: int
        :type restrictions: List[List[int]]
        :type requests: List[List[int]]
        :rtype: List[bool]
        """
        parent = list(range(n))

        def find(person):
            root = person
            while parent[root] != root:
                root = parent[root]
            while parent[person] != root:
                parent[person], person = root, parent[person]
            return root

        answer = []
        for first, second in requests:
            left = find(first)
            right = find(second)
            if left == right:
                answer.append(True)
                continue
            allowed = True
            for banned_one, banned_two in restrictions:
                one = find(banned_one)
                two = find(banned_two)
                if (one == left and two == right) or (one == right and two == left):
                    allowed = False
                    break
            answer.append(allowed)
            if allowed:
                parent[left] = right
        return answer
