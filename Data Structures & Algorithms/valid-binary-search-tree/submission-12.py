# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(root):
            if not root:
                return True
            left = root.left
            right = root.right 
            if not left and not right:
                return True
            if not left or not right:
                return True
            if left.val >= root.val or right.val <= root.val:
                return False
            else:
                return dfs(root.right) and dfs(root.left)
        return dfs(root)