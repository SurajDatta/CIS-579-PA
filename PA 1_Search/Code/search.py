# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """

    stack_ds = util.Stack()

    start_state = problem.getStartState()
    stack_ds.push((start_state, []))

    visited_nodes = set()

    expanded_nodes = 0

    while stack_ds.isEmpty() == False:
        popped_item = stack_ds.pop()
        expanded_nodes = expanded_nodes + 1

        current_state = popped_item[0]
        path = popped_item[1]

        if problem.isGoalState(current_state):
                return path, expanded_nodes

        if current_state not in visited_nodes:
            visited_nodes.add(current_state)

            next_state_list = problem.getSuccessors(current_state)

            for i in range(len(next_state_list)):
                current_triple = next_state_list[i]
                next_state = current_triple[0]
                action = current_triple[1]
                #cost = current_triple[2] 

                if (next_state in visited_nodes) == False:

                    new_path = list(path)
                    new_path.append(action)
                    
                    stack_ds.push((next_state, new_path))

    return[], expanded_nodes

def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"

    start_state = problem.getStartState()

    queue_ds = util.Queue()
    queue_ds.push((start_state, []))

    visited_nodes = set()
    expanded_nodes = 0

    while queue_ds.isEmpty() == False:
        popped_item = queue_ds.pop()
        expanded_nodes = expanded_nodes + 1
    
        current_state = popped_item[0]
        path = popped_item[1]

        if problem.isGoalState(current_state):
                return path, expanded_nodes

        if current_state not in visited_nodes:
            visited_nodes.add(current_state)

            next_state_list = problem.getSuccessors(current_state)

            for i in range(len(next_state_list)):
                current_triple = next_state_list[i]
                next_state = current_triple[0]
                action = current_triple[1]
                cost = current_triple[2] 

                if (next_state in visited_nodes) == False:

                    new_path = list(path)
                    new_path.append(action)
                    
                    queue_ds.push((next_state, new_path))

    return [], expanded_nodes




def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"

    pqueue_ds = util.PriorityQueue()

    start_state = problem.getStartState()
    
    pqueue_ds.push((start_state, [], 0), 0)
    visited_nodes = {}

    expanded_nodes = 0

    while pqueue_ds.isEmpty() == False:
        popped = pqueue_ds.pop()
        expanded_nodes = expanded_nodes + 1

        current_state = popped[0]
        path = popped[1]
        current_cost = popped[2]

        if problem.isGoalState(current_state):
            return path, expanded_nodes

        if (current_state in visited_nodes) == False or (current_cost < visited_nodes[current_state]):
            
            visited_nodes[current_state] = current_cost

            next_states = problem.getSuccessors(current_state)

            for i in range(len(next_states)):
                current_triple = next_states[i]
                next_state = current_triple[0]
                action = current_triple[1]
                cost = current_triple[2] 


                new_path = list(path)
                new_path.append(action)
                
                new_cost = current_cost + cost
                
                pqueue_ds.push((next_state, new_path, new_cost), new_cost)

    return [], expanded_nodes


def iterativeDeepeningSearch(problem: SearchProblem):

    depth_limit = 0
    expanded_nodes = 0
    
    while True:
        stack_ds = util.Stack()
        start_state = problem.getStartState()
        
        stack_ds.push((start_state, [], 0))
        visited_nodes = {}
        cuttoff = False
        
        while stack_ds.isEmpty() == False:

            popped = stack_ds.pop()
            expanded_nodes = expanded_nodes + 1
            
            current_state = popped[0]
            path = popped[1]
            current_depth = popped[2]
            
            if problem.isGoalState(current_state):
                return path, expanded_nodes
                
            if current_depth == depth_limit:
                cuttoff = True
                continue
                
            if (current_state in visited_nodes) == False or current_depth < visited_nodes[current_state]:
                visited_nodes[current_state] = current_depth
                
                next_states = problem.getSuccessors(current_state)
                
                for i in range(len(next_states)):
                    current_triple = next_states[i]
                    next_state = current_triple[0]
                    action = current_triple[1]
                    
                    new_path = list(path)
                    new_path.append(action)
                    
                    stack_ds.push((next_state, new_path, current_depth + 1))
                    
        if cuttoff == False:
            return [], expanded_nodes

        depth_limit = depth_limit + 1


def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def greedyBestFirstSearch(problem: SearchProblem, heuristic=nullHeuristic):
   
    pqueue_ds = util.PriorityQueue()

    start_state = problem.getStartState()
    
    init_h_cost = heuristic(start_state, problem)
    
    pqueue_ds.push((start_state, [], 0), init_h_cost)
    visited_nodes = {}

    expanded_nodes = 0

    while pqueue_ds.isEmpty() == False:
        popped = pqueue_ds.pop()
        expanded_nodes = expanded_nodes + 1
        current_state = popped[0]
        path = popped[1]
        current_cost = popped[2]

        if problem.isGoalState(current_state):
            return path, expanded_nodes

        if (current_state in visited_nodes) == False or (current_cost < visited_nodes[current_state]):
            
            visited_nodes[current_state] = current_cost

            next_states = problem.getSuccessors(current_state)
            for i in range(len(next_states)):
                current_triple = next_states[i]
                next_state = current_triple[0]
                action = current_triple[1]
                cost = current_triple[2] 

                new_path = list(path)
                new_path.append(action)
                new_cost = current_cost + cost
                
                heuristic_cost = heuristic(next_state, problem)
                pqueue_ds.push((next_state, new_path, new_cost), heuristic_cost)

    return [], expanded_nodes

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"

    pqueue_ds = util.PriorityQueue()

    start_state = problem.getStartState()
    

    init_fn_cost = 0 + heuristic(start_state, problem)
    

    pqueue_ds.push((start_state, [], 0), init_fn_cost)
    visited_nodes = {}

    expanded_nodes = 0

    while pqueue_ds.isEmpty() == False:
        popped = pqueue_ds.pop()
        expanded_nodes = expanded_nodes + 1

        current_state = popped[0]
        path = popped[1]
        current_cost = popped[2]

        if problem.isGoalState(current_state):
            return path, expanded_nodes

        if (current_state in visited_nodes) == False or (current_cost < visited_nodes[current_state]):
            
            visited_nodes[current_state] = current_cost

            next_states = problem.getSuccessors(current_state)

            for i in range(len(next_states)):
                current_triple = next_states[i]
                next_state = current_triple[0]
                action = current_triple[1]
                cost = current_triple[2] 

                new_cost = current_cost + cost

                if (next_state in visited_nodes) == False or (new_cost < visited_nodes[next_state]):

                    new_path = list(path)
                    new_path.append(action)
                    
                    fn_cost = new_cost + heuristic(next_state, problem)
                    
                    pqueue_ds.push((next_state, new_path, new_cost), fn_cost)

    return [], expanded_nodes

def manhattanDistanceHeuristic(state, problem=None):
    goal_pos = {
        1: (0, 0), 2: (0, 1), 3: (0, 2),
        8: (1, 0), 0: (1, 1), 4: (1, 2),
        7: (2, 0), 6: (2, 1), 5: (2, 2)
    }
    
    total_distance = 0
    
    for i in range(3):
        for j in range(3):
            tile_value = state.cells[i][j]
            
            if tile_value != 0:

                target_pos = goal_pos[tile_value]
                target_i = target_pos[0]
                target_j = target_pos[1]
                
                i_diff = abs(i - target_i)
                j_diff = abs(j - target_j)
                
                total_distance = total_distance + i_diff + j_diff
                
    return total_distance

def misplacedTilesHeuristic(state, problem=None):
    goal_pos = {
        1: (0, 0), 2: (0, 1), 3: (0, 2),
        8: (1, 0), 0: (1, 1), 4: (1, 2),
        7: (2, 0), 6: (2, 1), 5: (2, 2)
    }
    
    misplaced_tiles = 0
    
    for i in range(3):
        for j in range(3):
            tile_value = state.cells[i][j]

            if tile_value != 0:
                
                target_pos = goal_pos[tile_value]
                target_i = target_pos[0]
                target_j = target_pos[1]
                
                if i != target_i or j != target_j:
                    misplaced_tiles = misplaced_tiles + 1
                    
    return misplaced_tiles

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
ids = iterativeDeepeningSearch
astar = aStarSearch
ucs = uniformCostSearch
gbs = greedyBestFirstSearch
