# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:

        def dfs(node, sum_so_far):
            if not node:
                return False

            # process the node
            sum_so_far += node.val

            # check targetSum
            if (node.left is None and node.right is None and sum_so_far == targetSum):
                return True

            # recursive calls
            return dfs(node.left, sum_so_far) or dfs(node.right, sum_so_far)

        return dfs(root, 0)
            






            


        