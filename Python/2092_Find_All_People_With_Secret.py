# Author: Kaustav Ghosh
# Problem: Find All People With Secret
# Approach: Within a single instant every meeting happening then can relay the secret onward, so all the people meeting at that instant form groups that share whatever any of them knows, which union-find builds. Knowledge must not leak backwards in time, so the groups are only allowed to live for the instant that created them: the meetings are taken in time order, one whole instant at a time, and after deciding who learned the secret the group structure is torn down so a later instant starts from scratch. Deciding is two passes over the instant's meetings, the first noting which groups contain somebody who already knew and the second marking everyone in such a group, which keeps the reading and the writing from interfering.

class Solution(object):
    def findAllPeople(self, n, meetings, firstPerson):
        """
        :type n: int
        :type meetings: List[List[int]]
        :type firstPerson: int
        :rtype: List[int]
        """
        parent = list(range(n))

        def find(person):
            while parent[person] != person:
                parent[person] = parent[parent[person]]
                person = parent[person]
            return person

        knows = [False] * n
        knows[0] = True
        knows[firstPerson] = True

        meetings.sort(key=lambda meeting: meeting[2])
        index = 0
        total = len(meetings)
        while index < total:
            moment = meetings[index][2]
            group = []
            while index < total and meetings[index][2] == moment:
                one, two = meetings[index][0], meetings[index][1]
                group.append((one, two))
                left = find(one)
                right = find(two)
                if left != right:
                    parent[left] = right
                index += 1
            informed = set()
            for one, two in group:
                if knows[one] or knows[two]:
                    informed.add(find(one))
            for one, two in group:
                if find(one) in informed:
                    knows[one] = True
                    knows[two] = True
            for one, two in group:
                parent[one] = one
                parent[two] = two

        return [person for person in range(n) if knows[person]]
