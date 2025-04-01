from src.utils import *

def tabu_search(dataTable, initial_solution=None, max_iterations=100, tabu_list_size=10, num_neighbors=5):
    current_solution = createRandomSolution(dataTable) if initial_solution is None else initial_solution
    best_solution = deepcopy(current_solution)
    best_solution_score = evaluateSolution(dataTable, best_solution)
    tabu_list = []

    for _ in range(max_iterations):
        neighbors = generateNeighbors(dataTable, current_solution, num_neighbors)
        best_neighbor = None
        best_neighbor_score = float('-inf')

        for neighbor in neighbors:
            if neighbor not in tabu_list:
                neighbor_score = evaluateSolution(dataTable, neighbor)
                if neighbor_score > best_neighbor_score:
                    best_neighbor = neighbor
                    best_neighbor_score = neighbor_score

        if best_neighbor is None: break

        if best_neighbor_score > best_solution_score:
            best_solution = deepcopy(best_neighbor)
            best_solution_score = best_neighbor_score

        current_solution = deepcopy(best_neighbor)
        tabu_list.append(current_solution)

        if len(tabu_list) > tabu_list_size:
            tabu_list.pop(0)

    return best_solution
