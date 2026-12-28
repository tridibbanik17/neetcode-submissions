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


# # BFS approach
# class Solution:
#     def maxDepth(self, root: Optional[TreeNode]) -> int:
#         if root == None:
#             return 0
        
#         level = 0  
#         q = deque([root])

#         while q:
#             for _ in range(len(q)):
#                 node = q.popleft()
#                 if node.left != None:
#                     q.append(node.left)
#                 if node.right != None:
#                     q.append(node.right)
#             level += 1
#         return level

## Iterative DFS

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0
        
        res = 1
        stack = [[root,1]]

        while stack:
            node, depth = stack.pop()

            if node:
                res = max(res, depth)
                stack.append([node.left, depth + 1])
                stack.append([node.right, depth + 1])
        
        return res

        