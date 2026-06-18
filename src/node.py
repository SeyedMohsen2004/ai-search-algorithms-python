class Node:
    """Search tree node"""
    
    def __init__(self, state, parent=None, action=None, path_cost=0, depth=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.path_cost = path_cost
        self.depth = depth
    
    def expand(self, problem):
        """Generate child nodes using problem"""
        children = []
        for action in problem.actions(self.state):
            next_state = problem.result(self.state, action)
            cost = self.path_cost + problem.step_cost(self.state, action, next_state)
            child = Node(next_state, self, action, cost, self.depth + 1)
            children.append(child)
        return children
    
    def path(self):
        """Return path from root to this node (list of nodes)"""
        node, path_back = self, []
        while node:
            path_back.append(node)
            node = node.parent
        return list(reversed(path_back))
    
    def solution(self):
        """Return list of actions from root to this node"""
        return [node.action for node in self.path() if node.action is not None]
    
    def __repr__(self):
        return f"Node(state={self.state}, cost={self.path_cost}, depth={self.depth})"
    
    def __lt__(self, other):
        if self.path_cost != other.path_cost:
            return self.path_cost < other.path_cost
        return self.depth < other.depth