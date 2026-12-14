# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        # if not preorder or not inorder:
        #     return None

        # root = TreeNode(preorder[0])
        # mid = inorder.index(preorder[0])
        # root.left = self.buildTree(preorder[1 : mid+1], inorder[:mid])
        # root.right = self.buildTree(preorder[mid+1 :], inorder[mid+1 :])
        # return root

        # Map each value to its index in inorder for O(1) lookup
        inorder_map = {value: i for i, value in enumerate(inorder)}

        # This pointer tracks the current root in preorder
        preorder_index = 0

        def build(left, right):
            """
            Builds a subtree using inorder boundaries [left, right].
            """
            nonlocal preorder_index

            # No nodes in this subtree
            if left > right:
                return None

            # preorder tells us the root
            root_val = preorder[preorder_index]
            preorder_index += 1

            root = TreeNode(root_val)

            # inorder tells us where left/right split
            mid = inorder_map[root_val]

            # Build left subtree from inorder[left : mid - 1]
            root.left = build(left, mid - 1)

            # Build right subtree from inorder[mid + 1 : right]
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)       