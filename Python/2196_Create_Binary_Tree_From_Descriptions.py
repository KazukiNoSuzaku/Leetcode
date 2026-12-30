# Author: Kaustav Ghosh
# Problem: Create Binary Tree From Descriptions
# Approach: Values are unique, so a single table from value to node lets every description be applied immediately without caring about the order they arrive in: both endpoints are created on first mention and then linked. The root is the only value that never appears as a child, so the children are tracked in a set alongside and the one parent value missing from it is the root.

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution(object):
    def createBinaryTree(self, descriptions):
        """
        :type descriptions: List[List[int]]
        :rtype: Optional[TreeNode]
        """
        nodes = {}
        children = set()
        for parent, child, is_left in descriptions:
            if parent not in nodes:
                nodes[parent] = TreeNode(parent)
            if child not in nodes:
                nodes[child] = TreeNode(child)
            if is_left:
                nodes[parent].left = nodes[child]
            else:
                nodes[parent].right = nodes[child]
            children.add(child)
        for parent, _, _ in descriptions:
            if parent not in children:
                return nodes[parent]
        return None
