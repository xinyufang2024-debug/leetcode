from binary_tree import TreeNode, BinaryTree

class Solution:
    def maxDepth_iter(self, root: TreeNode | None) -> int:
        # iterative solution: whenever a node is visited, remember its depth from the top
        if root is None:
            return 0
        maxDepth = 0
        stack = [(root, 1)]
        while stack:
            node, depth = stack.pop()
            maxDepth = max(maxDepth, depth)
            if node.left is not None:
                stack.append((node.left, depth + 1))
            if node.right is not None:
                stack.append((node.right, depth + 1))
        return maxDepth


    def maxDepth(self, root: TreeNode | None) -> int:
        # idea: use DFS to explore the whole tree and record largest depth
        # time O(n), space O(h) where h = height of tree, h = log(n) in the worst case
        if root is None:
            return 0
        # recursive
        # print("At node:", root.val)
        leftMax = 1 + self.maxDepth(root.left)
        rightMax = 1 + self.maxDepth(root.right)
        return max(leftMax, rightMax)
    

# test
vals = [3,9,20,None,None,15,7]
# vals = [1, None, 2]
tree = BinaryTree(vals)
print(Solution().maxDepth_iter(tree.root))