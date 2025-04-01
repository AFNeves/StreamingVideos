from src.utils import *

def local_search(dataTable, initial_solution=None, max_iterations=100, firstAccept=False):
    best_solution = createRandomSolution(dataTable) if initial_solution is None else initial_solution
    best_solution_score = evaluateSolution(dataTable, best_solution)

    for _ in range(max_iterations):
        neighbors = generateNeighbors(dataTable, best_solution)
        best_neighbor = None
        best_neighbor_score = float('-inf')

        for neighbor in neighbors:
            neighbor_score = evaluateSolution(dataTable, neighbor)
            if neighbor_score > best_neighbor_score:
                best_neighbor = neighbor
                best_neighbor_score = neighbor_score
                if firstAccept: break

        if best_neighbor_score > best_solution_score:
            best_solution = deepcopy(best_neighbor)
            best_solution_score = best_neighbor_score
        else:
            break

    return best_solution

def local_search_random_restart(dataTable, num_restarts=5, max_iterations=100, firstAccept=False):
    best_solution = None
    best_solution_score = float('-inf')

    for _ in range(num_restarts):
        initial_solution = createRandomSolution(dataTable)

        local_optimum = local_search(dataTable, initial_solution, max_iterations, firstAccept)
        local_optimum_score = evaluateSolution(dataTable, local_optimum)

        if local_optimum_score > best_solution_score:
            best_solution = deepcopy(local_optimum)
            best_solution_score = local_optimum_score

    return best_solution
