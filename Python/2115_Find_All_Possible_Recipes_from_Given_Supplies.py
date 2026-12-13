# Author: Kaustav Ghosh
# Problem: Find All Possible Recipes from Given Supplies
# Approach: A recipe becomes makeable the moment its last missing ingredient appears, and a finished recipe can itself serve as an ingredient, so the recipes depend on one another and must be unlocked in order. Counting how many ingredients each recipe still lacks, and recording for each ingredient which recipes are waiting on it, turns this into a cascade: the starting supplies release the recipes waiting on them, each recipe whose count falls to zero is made and then released as an ingredient in its turn. A recipe caught in a cycle of mutual dependencies never has its count reach zero and so is never made, which is handled without any cycle detection.

class Solution(object):
    def findAllRecipes(self, recipes, ingredients, supplies):
        """
        :type recipes: List[str]
        :type ingredients: List[List[str]]
        :type supplies: List[str]
        :rtype: List[str]
        """
        from collections import defaultdict, deque
        waiting_on = defaultdict(list)
        missing = {}
        for index, recipe in enumerate(recipes):
            missing[recipe] = len(ingredients[index])
            for item in ingredients[index]:
                waiting_on[item].append(recipe)

        made = []
        available = deque(supplies)
        while available:
            item = available.popleft()
            for recipe in waiting_on[item]:
                missing[recipe] -= 1
                if missing[recipe] == 0:
                    made.append(recipe)
                    available.append(recipe)
        return made
