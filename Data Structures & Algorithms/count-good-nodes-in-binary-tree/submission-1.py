# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(node, max_so_far):

            # Base case: no node means no good nodes
            if not node:
                return 0

            # Current node is good if its value is at least
            # the largest value seen on the path so far
            is_good = 1 if node.val >= max_so_far else 0 
            
            # Update the maximum value for children
            max_so_far = max(max_so_far, node.val)
                
            # Count good nodes in current subtree
            return is_good + dfs(node.left, max_so_far) + dfs(node.right, max_so_far)
        
        return dfs(root, root.val)