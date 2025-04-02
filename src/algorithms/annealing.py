import math

from src.utils import *

def simulatedAnnealing(dataTable, initial_solution=None, initial_temp=100, alpha=0.99, stopping_temp=10):
    current_solution = createRandomSolution(dataTable) if initial_solution is None else initial_solution
    best_solution = deepcopy(current_solution)
    best_solution_score = evaluateSolution(dataTable, best_solution)
    current_temp = initial_temp

    while current_temp > stopping_temp:
        current_score = evaluateSolution(dataTable, current_solution)
        neighbors = generateNeighbors(dataTable, current_solution)

        for neighbor in neighbors:
            neighbor_score = evaluateSolution(dataTable, neighbor)
            if neighbor_score > current_score:
                current_solution = deepcopy(neighbor)
                if neighbor_score > best_solution_score:
                    best_solution = deepcopy(neighbor)
                    best_solution_score = neighbor_score
                break
            else:
                acceptance_probability = math.exp((neighbor_score - current_score) / current_temp)
                if random.random() < acceptance_probability:
                    current_solution = neighbor
                    break

        current_temp *= alpha
        
    return best_solution
