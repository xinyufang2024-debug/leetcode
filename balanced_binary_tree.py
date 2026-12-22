from binary_tree import TreeNode, BinaryTree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced_early_terminate(self, root: TreeNode | None) -> bool:
        result = True
        def depth(node: TreeNode | None) -> int:
            if node is None:
                return 0
            left = depth(node.left)
            if left == -1:
                return -1
            # if left subtree imbalanced, then do not explore the right subtree, and propogate this upwards immediately
            
            right = depth(node.right)
            if right == -1:
                return -1

            if abs(left - right) > 1:
                return -1
                # print("Unbalanced at Node", node.val)

            # the final return is only executed if the subtree is balanced!
            return max(left, right) + 1
        
        return depth(root) != -1
     
    def isBalanced(self, root: TreeNode | None) -> bool:
        # if root is None:
        #     return True
        result = True
        def depth(node: TreeNode | None) -> int:
            nonlocal result
            if node is None:
                return -1
            left = depth(node.left) + 1
            right = depth(node.right) + 1
            diff = left - right
            if diff > 1 or diff < -1:
                result = False
                # print("Unbalanced at Node", node.val)
            return max(left, right)
        depth(root)
        return result

# test
vals = [3,9,20,None,None,15,7,8]
vals = [1, None, 2]
# vals = [1,2,3,4,5]
vals = [1,2,2,3,3,None,None,4,4]
tree = BinaryTree(vals)
print(Solution().isBalanced_early_terminate(tree.root))