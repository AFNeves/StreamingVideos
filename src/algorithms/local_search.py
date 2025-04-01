from src.utils import *

def local_search(graph, initial_solution=None, max_iterations=100):
    current_solution = createRandomSolution(graph) if initial_solution is None else initial_solution
    best_solution = deepcopy(current_solution)
    best_score = evaluateSolution(graph, best_solution)

    for _ in range(max_iterations):
        neighbors = generateNeighbors(graph, current_solution)
        best_neighbor = None
        best_neighbor_score = float('-inf')

        for neighbor in neighbors:
            neighbor_score = evaluateSolution(graph, neighbor)
            if neighbor_score > best_neighbor_score:
                best_neighbor = neighbor
                best_neighbor_score = neighbor_score

        if best_neighbor_score > best_score:
            best_solution = deepcopy(best_neighbor)
            best_score = best_neighbor_score
            current_solution = deepcopy(best_neighbor)
        else:
            break

    return best_solution
