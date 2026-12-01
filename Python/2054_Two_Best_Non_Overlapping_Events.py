# Author: Kaustav Ghosh
# Problem: Two Best Non-Overlapping Events
# Approach: At most two events may be attended and they must not overlap, so fixing the earlier one reduces the question to the most valuable event starting strictly after it ends. Sorting the events by start time makes those candidates a contiguous tail of the list, and a suffix maximum over the sorted values answers each one in constant time once the tail's first index is located by binary search on the start times. Every event is considered as the earlier choice, paired with the best available partner or with nothing at all, which also covers attending a single event.

class Solution(object):
    def maxTwoEvents(self, events):
        """
        :type events: List[List[int]]
        :rtype: int
        """
        import bisect
        ordered = sorted(events)
        starts = [event[0] for event in ordered]
        count = len(ordered)

        best_from = [0] * (count + 1)
        for index in range(count - 1, -1, -1):
            best_from[index] = max(best_from[index + 1], ordered[index][2])

        answer = 0
        for start, end, value in ordered:
            following = bisect.bisect_right(starts, end)
            total = value + best_from[following]
            if total > answer:
                answer = total
        return answer
