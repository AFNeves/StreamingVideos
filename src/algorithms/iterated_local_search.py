from .local_search import *

def iterated_local_search(dataTable, initial_solution=None, ls_iterations=100, ils_iterations=100, num_neighbors=5, perturbation_strength=3):
    current_solution = createRandomSolution(dataTable) if initial_solution is None else initial_solution
    best_solution = deepcopy(current_solution)
    best_solution_score = evaluateSolution(dataTable, best_solution)

    for _ in range(ils_iterations):
        local_optimum = local_search(dataTable, current_solution, ls_iterations, num_neighbors)
        local_optimum_score = evaluateSolution(dataTable, local_optimum)

        if local_optimum_score > best_solution_score:
            best_solution = deepcopy(local_optimum)
            best_solution_score = local_optimum_score

        if local_optimum_score == best_solution_score:
            perturbation_strength += 1

        current_solution = generatePerturbation(dataTable, local_optimum, perturbation_strength)

    return best_solution
