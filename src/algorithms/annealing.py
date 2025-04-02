import math

from src.utils import *

def simulatedAnnealing(graph, initial_solution=None, initial_temp=100, alpha=0.99, stopping_temp=10):
    current_solution = createRandomSolution(graph) if initial_solution is None else initial_solution
    current_temp = initial_temp
    best_solution = current_solution
    best_score = evaluateSolution(graph, best_solution)

    while current_temp > stopping_temp:
        neighbours = generateNeighbors(graph, current_solution)
        current_score = evaluateSolution(graph, current_solution)

        for neighbour in neighbours:
            neighbour_score = evaluateSolution(graph, neighbour)

            if neighbour_score > current_score:
                current_solution = neighbour
                if neighbour_score > best_score:
                    best_solution = neighbour
                    best_score = neighbour_score
                break
            
            else:
                acceptance_probability = math.exp((neighbour_score - current_score) / current_temp)
                if random.random() < acceptance_probability:
                    current_solution = neighbour
                    break
            
        current_temp *= alpha
        
    return best_solution
