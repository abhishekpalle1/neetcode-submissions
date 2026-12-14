# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Both nodes are empty
        if not p and not q:
            return True

        # One is empty, the other isn't
        if not p or not q:
            return False

        # Values don't match
        if p.val != q.val:
            return False
        
        # Compare left subtrees and right subtrees        
        return (
            self.isSameTree(p.left, q.left) and 
            self.isSameTree(p.right, q.right)
        )