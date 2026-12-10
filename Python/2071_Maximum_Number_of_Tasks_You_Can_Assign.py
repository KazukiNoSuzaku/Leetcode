# Author: Kaustav Ghosh
# Problem: Maximum Number of Tasks You Can Assign
# Approach: If some number of tasks can be completed then so can any smaller number, so the answer is found by binary searching that count and testing each candidate. Testing a count is where the real work is: the easiest tasks of that many and the strongest workers of that many are always the best choice, and those tasks are then settled hardest first. Walking the workers from strongest downward, every worker who could manage the current task once boosted joins a pool kept in ascending order, and the decision is local: if the strongest in the pool clears the task unaided it takes it, which spends no pill, and otherwise everyone in the pool needs a boost so the weakest is used and a pill is spent, saving the stronger ones for the harder tasks still to come. Running out of pool or out of pills means that count is impossible.

class Solution(object):
    def maxTaskAssign(self, tasks, workers, pills, strength):
        """
        :type tasks: List[int]
        :type workers: List[int]
        :type pills: int
        :type strength: int
        :rtype: int
        """
        from collections import deque
        tasks.sort()
        workers.sort()

        def feasible(count):
            pool = deque()
            index = len(workers) - 1
            weakest_allowed = len(workers) - count
            remaining = pills
            for position in range(count - 1, -1, -1):
                task = tasks[position]
                while index >= weakest_allowed and workers[index] + strength >= task:
                    pool.appendleft(workers[index])
                    index -= 1
                if not pool:
                    return False
                if pool[-1] >= task:
                    pool.pop()
                else:
                    if remaining == 0:
                        return False
                    remaining -= 1
                    pool.popleft()
            return True

        low = 0
        high = min(len(tasks), len(workers))
        while low < high:
            middle = (low + high + 1) // 2
            if feasible(middle):
                low = middle
            else:
                high = middle - 1
        return low
