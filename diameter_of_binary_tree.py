from binary_tree import TreeNode, BinaryTree

class Solution:
    def diameterOfBinaryTree_faster(self, root: TreeNode | None) -> int:
        # idea: compute the height of each node recursively, where height is defined as max of left and right paths
        # update diameter along the way
        # time: O(n), space O(h) because of recursion
        diameter  = 0

        def height(node: TreeNode | None) -> int:
            nonlocal diameter
            if node is None:
                return -1
            left = height(node.left) + 1
            right = height(node.right) + 1
            d = left + right
            if d > diameter:
                diameter = d
            return max(left, right)
        
        height(root)

        return diameter

    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        # idea: the endpoints must be leaves, but the root of the path can be any node
        # the longest path with root x is the sum of the longest paths to a leaf on the left and on the right
        # so one can recursively/iteratively compute the left_depth and right_depth of each node and find the largest sum
        # this should be O(n) time and O(n) space
        if root is None:
            return 0

        lengths = {}

        def leftAndRightLongestPath(root: TreeNode | None) -> list[int]:
            # outputs a list of two integers, the first one is the length of the longest path on the left, the second is the length of the longest path on the right
            if root is None:
                return [-1, -1]
            left = max(leftAndRightLongestPath(root.left)) + 1
            right = max(leftAndRightLongestPath(root.right)) + 1
            lengths[root] = (left, right)
            return [left, right]

        leftAndRightLongestPath(root)

        diameter = 0
        node = root
        for n, tuple in lengths.items():
            (left, right) = tuple
            total = left + right
            if total > diameter:
                diameter = total
                node = n

        # print("Node:", node.val)
        return diameter

# test
vals = [3,9,20,None,None,15,7]
# vals = [1, None, 2]
# vals = [1,2,3,4,5]
tree = BinaryTree(vals)
print(Solution().diameterOfBinaryTree_faster(tree.root))