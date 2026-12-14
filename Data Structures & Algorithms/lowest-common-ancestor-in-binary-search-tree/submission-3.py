# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        curr = root

        while curr:
            # Both nodes are in the left subtree
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left

            # Both nodes are in the right subtree
            elif p.val > curr.val and q.val > curr.val:
                curr = curr.right

            # Split point found
            else:
                return curr
