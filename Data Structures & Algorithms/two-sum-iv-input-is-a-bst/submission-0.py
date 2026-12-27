# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorder(self,root,arr):
        if not root:
            return
        self.inorder(root.left,arr)
        arr.append(root.val)
        self.inorder(root.right,arr)
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        arr=[]
        self.inorder(root,arr)
        has={}
        for i in arr:
            if i in has:
                return True
            has[k-i]=i
        return False

