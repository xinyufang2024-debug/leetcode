
# Definition for a Node.
# class Node:
#     def __init__(self, val = 0, neighbors = None):
#         self.val = val
#         self.neighbors = neighbors if neighbors is not None else []
from graph import Node, Graph


from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # start by cloning the first node, create all its neighbors, and connect it to them (but not reversely)
        # remember the first node as completed, and all its old neighbors into a set to be explored
        # (this feels like BFS)
        # and then continue with the first neighbor to be explored (pop it), connect it to all its neighbors
        # and add all the newly created ones to the set to be explored
        if node is None:
            # empty graph
            return None

        old_to_explore = {node}
        old_to_new = {node: Node(node.val)}

        while old_to_explore:
            old_node = old_to_explore.pop()
            # print("exploring node:", old_node.val)
            new_node = old_to_new[old_node]
            # whenever a node is explored, create a new copy
    
            # each time an old_node is explored, we connect its new_node to all its neighbors
            for n in old_node.neighbors:
                # print("exploring neighbor:", n.val)
                # go through each neighbor that hasn't been completed
                if n not in old_to_new:
                    old_to_explore.add(n)
                    old_to_new[n] = Node(n.val)
                    print("created new node to explore:", n.val)
                new_node.neighbors.append(old_to_new[n])

            # print("completed node:", old_node.val)
            
        return old_to_new[node]


graph = Graph([[2, 4], [1, 3], [2, 4], [1, 3]])
cloned = Solution().cloneGraph(graph.root)

print(graph.listGraph())
print(Graph.to_adj_list(cloned))
# node = graph.nodes[1]
# print(node.neighbors)