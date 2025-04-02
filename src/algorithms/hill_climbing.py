from src.utils import *

def hillClimbing(dataTable, initial_solution=None, num_neighbors=5):
    best_solution = createRandomSolution(dataTable) if initial_solution is None else initial_solution
    best_solution_score = evaluateSolution(dataTable, best_solution)

    while True:
        neighbors = generateNeighbors(dataTable, best_solution, num_neighbors)
        neighborFound = False

        for neighbor in neighbors:
            neighbor_score = evaluateSolution(dataTable, neighbor)
            if neighbor_score > best_solution_score:
                best_solution = neighbor
                best_solution_score = neighbor_score
                neighborFound = True

        if not neighborFound: break

    return best_solution
