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
            
            if node or left or right:
                if not left:
                    val1 = 0
                else:
                    val1 = left.val
                if not right:
                    val2 = 0
                else:
                    val2 = right.val

                res = max(res, node.val + val1 + val2)

            if res < 0:
                return res

            res = max(res,dfs(node.left,res))
            res = max(res,dfs(node.right,res))

            return res
        
        return dfs(root,-999999999)
