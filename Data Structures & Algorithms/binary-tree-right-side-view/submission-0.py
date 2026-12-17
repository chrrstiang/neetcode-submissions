# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []

        if root is None:
            return []
        
        def dfs(node, res, level):
            if not res:
                res = []
            if node is None:
                return res
            elif len(res) == level:
                res.append(node.val)

            right = dfs(node.right, res, level + 1)
            left = dfs(node.left, right, level + 1)
            return left or right
        return dfs(root, [], 0)



