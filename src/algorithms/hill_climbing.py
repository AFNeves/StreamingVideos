from src.utils import *

def hillClimbing(graph, initial_solution=None):
    current_solution = createRandomSolution(graph) if initial_solution is None else initial_solution
    current_score = evaluateSolution(graph, current_solution)

    while True:
        neighbours = generateNeighbors(graph, current_solution)
        neighbourFound = False

        for neighbour in neighbours:
            neighbour_score = evaluateSolution(graph, neighbour)

            if neighbour_score > current_score: # If a neighbour doesn't produce a worse solution, we pursue it (using >= to avoid plateaus)
                current_solution = neighbour
                current_score = neighbour_score
                neighbourFound = True

        if not neighbourFound: break # If no neighbour produced a better solution, we terminate the algorithm and return the current solution

    return current_solution
