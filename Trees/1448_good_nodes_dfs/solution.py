# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def goodNodes(self, root):

        def max_count(node, new_max):
            if not node:
                return 0

            count = 1 if node.val >= new_max else 0
            new_max = max(node.val, new_max)

            count += max_count(node.left, new_max)
            count += max_count(node.right, new_max)

            return count

        return max_count(root, root.val)

