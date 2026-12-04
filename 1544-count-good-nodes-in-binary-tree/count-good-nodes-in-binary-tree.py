# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def goodNodes(self, root):
        """
        :type root: TreeNode
        :rtype: i
        nt
        """
        def dfs(node, maxval):
            if node is None:
                return 0
            
            count=0

            if(node.val>=maxval):
                count=1

            maxval=max(maxval,node.val)

            count+=dfs(node.left,maxval)
            count+=dfs(node.right,maxval)

            return count
        return dfs(root,root.val)
        