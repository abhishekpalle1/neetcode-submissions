# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        from collections import deque

        if root is None:
            return []

        queue = deque([root])
        result = []

        while queue:
            level_size = len(queue)

            result.append(queue[level_size-1].val)

            for i in range(level_size):

                node = queue.popleft()

                if node.left is not None:
                    queue.append(node.left)

                if node.right is not None:
                    queue.append(node.right)

        return result


