from src.utils import *

def local_search(dataTable, initial_solution=None, max_iterations=100, num_neighbors=5, firstAccept=False):
    """
    Implements the Local Search algorithm to find a near-optimal solution to the given problem.

    Args:
        dataTable: A data structure containing all the data parsed from the input file.
        initial_solution: (Optional) The starting solution. If None, a random solution is generated.
        max_iterations: The maximum number of iterations to run the algorithm.
        num_neighbors: The number of neighboring solutions to generate and evaluate in each iteration.
        firstAccept: If True, adopts a FirstAccept strategy, else adopts a BestAccept strategy.

    Returns:
        The best solution found during the search.
    """

    # Initialize algorithm variables
    best_solution = createRandomSolution(dataTable) if initial_solution is None else initial_solution
    best_solution_score = evaluateSolution(dataTable, best_solution)

    for _ in range(max_iterations):
        # Generate neighbors of the current solution
        neighbors = generateNeighbors(dataTable, best_solution, num_neighbors)
        best_neighbor = None
        best_neighbor_score = float('-inf')

        # Find the best neighbor
        for neighbor in neighbors:
            neighbor_score = evaluateSolution(dataTable, neighbor)
            if neighbor_score > best_neighbor_score:
                best_neighbor = neighbor
                best_neighbor_score = neighbor_score
                # If in FirstAccept mode, break on the first better neighbor
                if firstAccept: break

        # If no better neighbor is found, break the loop
        if best_neighbor_score == best_solution_score: break

        # Update the best solution if the best neighbor is better
        best_solution = deepcopy(best_neighbor)
        best_solution_score = best_neighbor_score

    return best_solution

def local_search_random_restart(dataTable, num_restarts=5, max_iterations=100, num_neighbors=5, firstAccept=False):
    """
    Implements the Local Search algorithm with Random Restarts to find a near-optimal solution to the given problem.

    Args:
        dataTable: A data structure containing all the data parsed from the input file.
        num_restarts: The number of random restarts to perform.
        max_iterations: The maximum number of iterations for the LS algorithm.
        num_neighbors: The number of neighboring solutions to generate and evaluate in each iteration.
        firstAccept: Neighbor selection policy to be used in the LS algorithm.

    Returns
        The best solution found during the search.
    """

    # Initialize algorithm variables
    best_solution = None
    best_solution_score = float('-inf')

    for _ in range(num_restarts):
        # Perform local search with a random restart
        local_optimum = local_search(dataTable, None, max_iterations, num_neighbors, firstAccept)
        local_optimum_score = evaluateSolution(dataTable, local_optimum)

        # Update the best solution if the local optimum is better
        if local_optimum_score > best_solution_score:
            best_solution = deepcopy(local_optimum)
            best_solution_score = local_optimum_score

    return best_solution
