class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class BinaryTree:
    def __init__(self, vals: list[int | None] = None):
        self.root: TreeNode | None = None
        if vals and vals[0] is not None: # avoid creating a tree if vals[0] == None
            self.root = TreeNode(vals[0])
            parents = [self.root]    
            left = True # the next slot to be filled is the left child
            for x in vals[1:]:
                if x is None:
                    if not left:
                        parents.pop(0)
                    left = not left
                    continue
                
                new_node = TreeNode(x)
                parents.append(new_node)
                if left:
                    parents[0].left = new_node
                    left = False
                else:
                    parents[0].right = new_node
                    parents.pop(0) # dequeue filled parent     
                    left = True   

    def listTree(self) -> list[int | None]:
            output = []
            if self.root is not None:
                traversed = [self.root]
                output.append(self.root.val)
                while traversed:
                    parent = traversed.pop(0)
                    if parent.left is not None:
                        output.append(parent.left.val)
                        traversed.append(parent.left)
                    else: 
                        output.append(None)
                    if parent.right is not None:
                        output.append(parent.right.val)
                        traversed.append(parent.right)
                    else:
                        output.append(None)
                while output and output[-1] is None:
                    output.pop()
            return output
    
vals = [3,9,20,None,None,15,7]

def main():
    tree = BinaryTree(vals)
    print(tree.listTree())

if __name__ == "__main__":
    main()