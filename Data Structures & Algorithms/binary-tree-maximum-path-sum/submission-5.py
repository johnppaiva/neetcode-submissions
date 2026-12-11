# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        def dfs(node,res):
            if not node:
                return 0
            

            left = node.left if node.left else None
            right = node.right if node.right else None
            
            if node and left and right:
                print('here')
                print(node.val,left.val,right.val)
                res = max(res, node.val + left.val + right.val)
            else:
                res = max(res,root.val)
                return res

            res = max(res,dfs(node.left,res))
            res = max(res,dfs(node.right,res))

            return res
        
        return dfs(root,-999999999)
