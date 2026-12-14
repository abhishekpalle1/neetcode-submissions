# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        # global variable
        diameter = 0

        # dfs returns height
        def dfs(curr):
            nonlocal diameter

            if not curr:
                return 0

            left = dfs(curr.left)
            right = dfs(curr.right)
            diameter = max(diameter, left + right)

            return 1 + max(left, right)

        dfs(root)
        return diameter