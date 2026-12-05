# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        #from collections import deque
        ans = []
        if not root:
            return ans
        level, queue = 0, [root]
        while queue:
            ans.append([])
            level_len = len(queue)
            for i in range(level_len):
                node = queue.pop(0)
                ans[level].append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            level += 1
        return ans
        