# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def treeSum(self, root: TreeNode) -> int:
        if not root:
            return 0
        # Sum = node value + left subtree sum + right subtree sum
        return root.val + self.treeSum(root.left) + self.treeSum(root.right)
