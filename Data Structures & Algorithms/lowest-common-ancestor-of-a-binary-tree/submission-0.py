# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def findLCA(node):
            if node is None:
                return None
            left = findLCA(node.left)
            right = findLCA(node.right)
            if p.val == node.val or q.val == node.val:
                return node
            elif left and right:
                return node
            else:
                return left or right
        return findLCA(root)
        

            