# Author: Kaustav Ghosh
# Problem: Time Needed to Buy Tickets
# Approach: The queue need not be simulated, because the person in question leaves after buying their last ticket and that fixes exactly how many tickets everyone else manages to buy first. Someone standing at or before that position gets a turn in every round the person is still queuing, so they buy the smaller of their own demand and the person's. Someone standing after them gets one round fewer, since the person departs before reaching them on the final pass, so their contribution is capped one lower. Adding those capped amounts across the queue gives the total number of purchases, and each purchase takes one unit of time.

class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        """
        :type tickets: List[int]
        :type k: int
        :rtype: int
        """
        wanted = tickets[k]
        total = 0
        for index, demand in enumerate(tickets):
            cap = wanted if index <= k else wanted - 1
            total += demand if demand < cap else cap
        return total
