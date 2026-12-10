# Author: Kaustav Ghosh
# Problem: Watering Plants
# Approach: The route is fixed, so the only thing to track is how much water is left in the can as the plants are reached in order. Each plant costs one step to walk to, and if the can cannot cover that plant the gardener must first return to the river and come back, which costs a round trip of twice the plant's distance from the start and refills the can. Walking the plants once while carrying the remaining water therefore accumulates the whole answer, since the single forward step is always paid and the detour is added only where the water runs short.

class Solution(object):
    def wateringPlants(self, plants, capacity):
        """
        :type plants: List[int]
        :type capacity: int
        :rtype: int
        """
        steps = 0
        water = capacity
        for index, needed in enumerate(plants):
            if water < needed:
                steps += 2 * index
                water = capacity
            steps += 1
            water -= needed
        return steps
