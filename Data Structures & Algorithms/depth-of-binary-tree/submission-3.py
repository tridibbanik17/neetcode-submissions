# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


## recursive approach
# class Solution:
#     def maxDepth(self, root: Optional[TreeNode]) -> int:
#         if root == None:
#             return 0
#         l = self.maxDepth(root.left)
#         r = self.maxDepth(root.right)
    
#         return 1 + max(l, r)


# Iterative DFS approach
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0
        
        level = 0  
        q = deque([root])

        while q:
            for _ in range(len(q)):
                node = q.popleft()
                if node.left != None:
                    q.append(node.left)
                if node.right != None:
                    q.append(node.right)
            level += 1
        return level
