# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    # recursive solution
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:
            return root
        temp = self.invertTree(root.right)
        root.right = self.invertTree(root.left)
        root.left = temp
        return root

    # iterative solution (basically the same logic as the list function below)
    # store each traversed node in a stack and reverse their children sequentially
    def invertTree_iter(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:
            return None

        stack = [root]
        while stack:
            node = stack.pop()
            node.left, node.right = node.right, node.left

            if node.left is not None:
                stack.append(node.left)
            if node.right is not None:
                stack.append(node.right)

        return root

    def listTree(self, root: TreeNode | None) -> list[int]:
        output = []
        traversed = [root]
        output.append(root.val)
        while traversed:
            parent = traversed.pop(0)
            if parent.left is not None:
                output.append(parent.left.val)
                traversed.append(parent.left)
            if parent.right is not None:
                output.append(parent.right.val)
                traversed.append(parent.right)
        return output

# build tree from list
# tree = [4,2,7,1,3,6,9]
tree = [2,1,3]
root = TreeNode(tree[0])
parents = [root]

for x in tree[1:]:
    new_node = TreeNode(x)
    parents.append(new_node)
    if parents[0].left is None:
        parents[0].left = new_node
    else:
        parents[0].right = new_node
        parents.pop(0) # dequeue filled parent


print(Solution().listTree(root))
print(Solution().listTree(Solution().invertTree(root)))

