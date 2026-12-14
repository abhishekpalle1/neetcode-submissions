# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def isSameTree(p, q):

            # Both empty
            if not p and not q:
                return True

            # One empty
            if not p or not q:
                return False

            # Values differ
            if p.val != q.val:
                return False

            return (
                isSameTree(p.left, q.left) 
                and isSameTree(p.right, q.right)
                )

        # Empty root can't contain non-empty subtree
        if not root:
            return False

        # Match found at current node
        if isSameTree(root, subRoot):
            return True
        
        # Otherwise search children
        return (
            self.isSubtree(root.left, subRoot) or 
            self.isSubtree(root.right, subRoot)
            )
