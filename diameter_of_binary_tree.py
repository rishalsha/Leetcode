# id=543 slug=diameter-of-binary-tree lang=python3

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        maxdia = 0

        def dfs(node):
            nonlocal maxdia


            if not node:
                return 0

            lh = dfs(node.left)
            rh = dfs(node.right)

            maxdia = max(maxdia, lh+rh)

            return 1+max(lh,rh)

        dfs(root)
        return maxdia

