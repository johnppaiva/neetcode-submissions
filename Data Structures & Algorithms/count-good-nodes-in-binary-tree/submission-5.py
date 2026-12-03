# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.max_node = 0
        self.res = 0
        def dfs(node):
            

            if not node:
                return 0

            self.max_node = max(self.max_node,node.val)

            if node.val >= self.max_node:
                self.res += 1

            return dfs(node.left) + dfs(node.right)

        dfs(root)
        return self.res