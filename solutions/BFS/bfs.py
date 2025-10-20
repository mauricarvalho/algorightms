# Definition for a binary tree node.
from collections import deque
from typing import Optional, List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return [] 
        return bfs(root)

def bfs(root: TreeNode):
    q = deque()
    visited = set({})
    matrix = []
    q.append(root)
    matrix.append([root.val])
    while len(q) > 0:
        node = q.pop()
        visited.add(node.val)
        level = []
        if node.left and (node.left).val not in visited:
            q.appendleft(node.left)
            level.append((node.left).val)
        if node.right and (node.right).val not in visited:
            q.appendleft(node.right)
            level.append((node.right).val)
        if len(level) > 0:
            matrix.append(level)
    return matrix