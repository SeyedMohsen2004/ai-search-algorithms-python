from abc import ABC, abstractmethod

class Problem(ABC):
    """Abstract class for defining a search problem"""
    
    def __init__(self, initial_state, goal_state):
        self.initial_state = initial_state
        self.goal_state = goal_state
    
    @abstractmethod
    def actions(self, state):
        """Return list of possible actions from state"""
        pass
    
    @abstractmethod
    def result(self, state, action):
        """Return new state after applying action to state"""
        pass
    
    @abstractmethod
    def step_cost(self, state, action, next_state):
        """Return cost of taking action from state to next_state"""
        pass
    
    @abstractmethod
    def heuristic(self, state):
        """Estimate distance from state to goal (for informed searches)"""
        pass
    
    def is_goal(self, state):
        return state == self.goal_state


class GraphProblem(Problem):
    """Graph routing problem with edge costs and optional heuristic values."""
    
    def __init__(self, initial_state, goal_state, graph, straight_line_distances):
        super().__init__(initial_state, goal_state)
        self.graph = graph
        self.sld = straight_line_distances
    
    def actions(self, state):
        return list(self.graph.get(state, {}).keys())
    
    def result(self, state, action):
        return action
    
    def step_cost(self, state, action, next_state):
        return self.graph[state][action]
    
    def heuristic(self, state):
        if state == self.goal_state:
            return 0
        return self.sld.get(state, {}).get(self.goal_state, 0)
    
    def __str__(self):
        return f"GraphProblem({self.initial_state} -> {self.goal_state})"


class EightPuzzleProblem(Problem):
    """8-puzzle problem with Manhattan heuristic."""
    
    def __init__(self, initial_state, goal_state=(1,2,3,4,5,6,7,8,0)):
        super().__init__(initial_state, goal_state)
        self.goal_positions = {val: (i//3, i%3) for i, val in enumerate(goal_state)}
    
    def actions(self, state):
        blank = state.index(0)
        row, col = divmod(blank, 3)
        moves = []
        if row > 0: moves.append('up')
        if row < 2: moves.append('down')
        if col > 0: moves.append('left')
        if col < 2: moves.append('right')
        return moves
    
    def result(self, state, action):
        blank = state.index(0)
        if action == 'up': new_blank = blank - 3
        elif action == 'down': new_blank = blank + 3
        elif action == 'left': new_blank = blank - 1
        elif action == 'right': new_blank = blank + 1
        else: raise ValueError("Invalid action")
        lst = list(state)
        lst[blank], lst[new_blank] = lst[new_blank], lst[blank]
        return tuple(lst)
    
    def step_cost(self, state, action, next_state):
        return 1
    
    def heuristic(self, state):
        total = 0
        for i, val in enumerate(state):
            if val != 0:
                goal_row, goal_col = self.goal_positions[val]
                curr_row, curr_col = divmod(i, 3)
                total += abs(curr_row - goal_row) + abs(curr_col - goal_col)
        return total
    
    def __str__(self):
        return f"EightPuzzleProblem({self.initial_state} -> {self.goal_state})"
