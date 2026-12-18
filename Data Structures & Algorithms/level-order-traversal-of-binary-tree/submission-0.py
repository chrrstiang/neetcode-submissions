# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        q = deque([root])
        res = [[root.val]]
        level = 0
        while q:
            level += 1
            res.append([])
            for _ in range(len(q)):
                node = q.popleft()
                if node.left:
                    res[level].append(node.left.val)
                    q.append(node.left)
                if node.right:
                    res[level].append(node.right.val)
                    q.append(node.right)
        res.pop()
        return res
