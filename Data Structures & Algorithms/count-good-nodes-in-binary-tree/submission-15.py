# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(root,max_node):
            if not root:
                return 0
            
            max_node = max(max_node,root.val)
            
            if root.val >= max_node:
                res = 1
            else:
                res = 0
            
            res += dfs(root.left,max_node)
            res += dfs(root.right, max_node)

            return res



        return dfs(root,float("-inf"))
