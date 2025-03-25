from utils import *

def tabuSearch(graph, max_iterations=100, tabu_list_size=10):
    current_solution = createRandomSolution(graph)
    best_solution = current_solution.copy()
    best_score = evaluateSolution(graph, best_solution)
    tabu_list = []

    for _ in range(max_iterations):
        neighbors = generateNeighbors(graph, current_solution)
        best_neighbor = None
        best_neighbor_score = float('inf')

        for neighbor in neighbors:
            if neighbor not in tabu_list:
                neighbor_score = evaluateSolution(graph, neighbor)
                if neighbor_score < best_neighbor_score:
                    best_neighbor = neighbor
                    best_neighbor_score = neighbor_score

        if best_neighbor is None: # if all neighbors are in the tabu list.
          best_neighbor = min(neighbors, key=lambda neighbor: evaluateSolution(graph, neighbor))
          best_neighbor_score = evaluateSolution(graph, best_neighbor)

        if best_neighbor_score < best_score:
            best_solution = best_neighbor.copy()
            best_score = best_neighbor_score

        current_solution = best_neighbor.copy()
        tabu_list.append(current_solution)

        if len(tabu_list) > tabu_list_size:
            tabu_list.pop(0)

    return best_solution
