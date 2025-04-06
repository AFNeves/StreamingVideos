from src.utils import *

def tabu_search(dataTable, initial_solution=None, max_iterations=100, tabu_list_size=10, num_neighbors=5):
    """
    Implements the Tabu Search algorithm to find a near-optimal solution to the given problem.

    Args:
        dataTable: A data structure containing all the data parsed from the input file.
        initial_solution: (Optional) The starting solution. If None, a random solution is generated.
        max_iterations: The maximum number of iterations to run the algorithm.
        tabu_list_size: The maximum size of the tabu list, which stores recently visited solutions.
        num_neighbors: The number of neighboring solutions to generate and evaluate in each iteration.

    Returns:
        The best solution found during the search.
    """

    # Initialize algorithm variables
    current_solution = createRandomSolution(dataTable) if initial_solution is None else initial_solution
    best_solution = deepcopy(current_solution)
    best_solution_score = evaluateSolution(dataTable, best_solution)
    tabu_list = []

    for _ in range(max_iterations):
        # Generate neighbors of the current solution
        neighbors = generateNeighbors(dataTable, current_solution, num_neighbors)
        best_neighbor = None
        best_neighbor_score = float('-inf')

        # Find the best neighbor that is not in the tabu list
        for neighbor in neighbors:
            if neighbor not in tabu_list:
                neighbor_score = evaluateSolution(dataTable, neighbor)
                if neighbor_score > best_neighbor_score:
                    best_neighbor = neighbor
                    best_neighbor_score = neighbor_score

        # If no valid neighbor is found, exit the loop
        if best_neighbor is None: break

        # Update the best solution if the best neighbor is better
        if best_neighbor_score > best_solution_score:
            best_solution = deepcopy(best_neighbor)
            best_solution_score = best_neighbor_score

        # Update the current solution and add it to the tabu list
        current_solution = deepcopy(best_neighbor)
        tabu_list.append(current_solution)

        # Maintain the size of the tabu list
        if len(tabu_list) > tabu_list_size:
            tabu_list.pop(0)

    return best_solution
