# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def leafSimilar(self, root1, root2):
        """
        :type root1: Optional[TreeNode]
        :type root2: Optional[TreeNode]
        :rtype: bool
        """

        def getleaves(root):
            leaves=[]

            def dfs(node):
                if node is None:
                    return
                if node.left is None and node.right is None:
                    leaves.append(node.val)
                    return
                
                dfs(node.left)
                dfs(node.right)

            dfs(root)
            return leaves
        
        return getleaves(root1)==getleaves(root2)

        