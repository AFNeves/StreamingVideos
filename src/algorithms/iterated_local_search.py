from .local_search import *

def iterated_local_search(dataTable, initial_solution=None, ls_iterations=100, ils_iterations=100, num_neighbors=5, perturbation_strength=3):
    """
    Implements the Iterated Local Search (ILS) algorithm to find a near-optimal solution to the given problem.

    Args:
        dataTable: A data structure containing all the data parsed from the input file.
        initial_solution: (Optional) The starting solution. If None, a random solution is generated.
        ls_iterations: The number of iterations for the LS algorithm.
        ils_iterations: The number of iterations for the ILS loop.
        num_neighbors: The number of neighboring solutions to generate and evaluate in each iteration.
        perturbation_strength: The strength of the perturbation applied to escape local optima.

    Returns:
        The best solution found during the search.
    """

    # Initialize algorithm variables
    current_solution = createRandomSolution(dataTable) if initial_solution is None else initial_solution
    best_solution = deepcopy(current_solution)
    best_solution_score = evaluateSolution(dataTable, best_solution)

    for _ in range(ils_iterations):
        # Find the local optimum using local search
        local_optimum = local_search(dataTable, current_solution, ls_iterations, num_neighbors)
        local_optimum_score = evaluateSolution(dataTable, local_optimum)

        # Update the best solution if the local optimum is better
        if local_optimum_score > best_solution_score:
            best_solution = deepcopy(local_optimum)
            best_solution_score = local_optimum_score

        # Apply more perturbation to escape local optima if no improvement is found
        if local_optimum_score == best_solution_score:
            perturbation_strength += 1

        # Generate a new solution by applying perturbations, escaping local optima
        current_solution = generatePerturbation(dataTable, local_optimum, perturbation_strength)

    return best_solution
