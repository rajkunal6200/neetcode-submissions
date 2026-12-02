
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldToNew = {}

        def dfs(node: 'Node') -> 'Node':
            if node in oldToNew:
                return oldToNew[node]

            copy = Node(node.val)
            oldToNew[node] = copy 

            for neighbor in node.neighbors:  
                copy.neighbors.append(dfs(neighbor))
                
            return copy

        return dfs(node) if node else None
