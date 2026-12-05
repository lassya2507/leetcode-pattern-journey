# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def new(low,root,high):
            if root is None:
                return True
            if not (low < root.val < high):
                return False
            left_y = new(low,root.left,root.val)
            right_y = new(root.val,root.right,high)
            return left_y and right_y
        return new(float("-inf"), root, float("inf"))