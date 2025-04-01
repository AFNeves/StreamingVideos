from .local_search import *

def ls_random_restart(graph, num_restarts=5, max_iterations=100):
    best_overall_solution = None
    best_overall_score = float('-inf')

    for _ in range(num_restarts):
        initial_solution = createRandomSolution(graph)

        local_optimum = local_search(graph, initial_solution, max_iterations)
        local_optimum_score = evaluateSolution(graph, local_optimum)

        if local_optimum_score > best_overall_score:
            best_overall_solution = deepcopy(local_optimum)
            best_overall_score = local_optimum_score

    return best_overall_solution
