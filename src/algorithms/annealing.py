from src.utils import *

def simulatedAnnealing(dataTable, initial_solution=None, initial_temp=100, alpha=0.99, stopping_temp=10):
    """
    Implements the Simulated Annealing algorithm to find a near-optimal solution to the given problem.

    Args:
        dataTable: A data structure containing all the data parsed from the input file.
        initial_solution: (Optional) The starting solution. If None, a random solution is generated.
        initial_temp: The initial temperature for the annealing schedule.
        alpha: The cooling rate, which determines how quickly the temperature decreases.
        stopping_temp: The temperature at which the algorithm stops.

    Returns:
        The best solution found during the search.
    """

    # Initialize algorithm variables
    current_solution = createRandomSolution(dataTable) if initial_solution is None else initial_solution
    best_solution = deepcopy(current_solution)
    best_solution_score = evaluateSolution(dataTable, best_solution)
    current_temp = initial_temp

    while current_temp > stopping_temp:
        # Generate a neighbor solution
        current_score = evaluateSolution(dataTable, current_solution)
        neighbors = generateNeighbors(dataTable, current_solution)

        # Evaluate the neighbors
        for neighbor in neighbors:
            neighbor_score = evaluateSolution(dataTable, neighbor)
            # Update current solution if the neighbor is better
            if neighbor_score > current_score:
                current_solution = deepcopy(neighbor)
                # Update the best solution if the neighbor is better
                if neighbor_score > best_solution_score:
                    best_solution = deepcopy(neighbor)
                    best_solution_score = neighbor_score
                break
            else:
                # Accept worse solutions with a certain probability
                acceptance_probability = math.exp((neighbor_score - current_score) / current_temp)
                if random.random() < acceptance_probability:
                    current_solution = neighbor
                    break

        # Update the temperature
        current_temp *= alpha

    return best_solution
