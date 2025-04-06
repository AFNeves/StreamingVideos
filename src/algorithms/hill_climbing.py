from src.utils import *

def hillClimbing(dataTable, initial_solution=None, num_neighbors=5):
    """
    Implements the Hill Climbing algorithm to find a near-optimal solution to the given problem.

    Args:
        dataTable: A data structure containing all the data parsed from the input file.
        initial_solution: (Optional) The starting solution. If None, a random solution is generated.
        num_neighbors: The number of neighboring solutions to generate and evaluate in each iteration.

    Returns:
        The best solution found during the search.
    """

    # Initialize algorithm variables
    best_solution = createRandomSolution(dataTable) if initial_solution is None else initial_solution
    best_solution_score = evaluateSolution(dataTable, best_solution)

    while True:
        # Generate neighbors of the current solution
        neighbors = generateNeighbors(dataTable, best_solution, num_neighbors)
        neighborFound = False

        # Find the best neighbor
        for neighbor in neighbors:
            neighbor_score = evaluateSolution(dataTable, neighbor)
            if neighbor_score > best_solution_score:
                best_solution = neighbor
                best_solution_score = neighbor_score
                neighborFound = True

        # If no better neighbor is found, break the loop
        if not neighborFound: break

    return best_solution
