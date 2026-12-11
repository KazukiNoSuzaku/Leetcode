# Author: Kaustav Ghosh
# Problem: Step-By-Step Directions From a Binary Tree Node to Another
# Approach: In a tree the only route between two nodes runs up to their lowest common ancestor and then down, so both routes from the root are worked out and compared. Building those routes by carrying a growing list of turns down the traversal would copy the list at every node and cost far too much on a deep tree, so instead one pass records each node's parent and the turn that reaches it, after which a route is recovered by climbing from the node to the root and reversing. The two routes share exactly the stretch above the common ancestor, so stripping their common prefix leaves the descent to each node: the start's remainder becomes that many upward moves and the destination's remainder is appended unchanged. The traversal uses an explicit stack because the tree may be a hundred thousand nodes deep.

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def getDirections(self, root, startValue, destValue):
        """
        :type root: Optional[TreeNode]
        :type startValue: int
        :type destValue: int
        :rtype: str
        """
        came_from = {}
        start_node = None
        dest_node = None
        stack = [root]
        while stack:
            node = stack.pop()
            if node.val == startValue:
                start_node = node
            if node.val == destValue:
                dest_node = node
            if node.left:
                came_from[node.left] = (node, 'L')
                stack.append(node.left)
            if node.right:
                came_from[node.right] = (node, 'R')
                stack.append(node.right)

        def route(node):
            turns = []
            while node in came_from:
                above, turn = came_from[node]
                turns.append(turn)
                node = above
            turns.reverse()
            return turns

        from_start = route(start_node)
        from_dest = route(dest_node)
        shared = 0
        while (shared < len(from_start) and shared < len(from_dest)
                and from_start[shared] == from_dest[shared]):
            shared += 1
        return 'U' * (len(from_start) - shared) + ''.join(from_dest[shared:])
