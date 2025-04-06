from src.utils import *

def genetic_algorithm(dataTable, population_size=50, generations=100, mutation_rate=0.1, elitism_percentage=1):
    """
    Implements a Genetic Algorithm to find a near-optimal solution to the given problem.

    Args:
        dataTable: A data structure containing all the data parsed from the input file.
        population_size: The number of individuals in the population.
        generations: The number of generations to evolve.
        mutation_rate: The probability of mutating an individual.
        elitism_percentage: The percentage of the best individuals to carry over to the next generation.

    Returns:
        The best solution found during the search.
    """

    # Initialize algorithm variables
    population = [createRandomSolution(dataTable) for _ in range(population_size)]
    elitism_count = int(population_size * elitism_percentage / 100)
    patience = generations * 0.1
    no_improvement = 0
    best_fitness = 0
    best_solution = None

    for generation in range(generations):
        # Adaptive k value based on generation
        k = adaptive_k(generation, generations, population_size)
        fitness_scores = [evaluateSolution(dataTable, solution) for solution in population]

        # Check for the best solution in the current generation
        for i, fitness in enumerate(fitness_scores):
            if fitness > best_fitness:
                best_fitness = fitness
                best_solution = population[i]
                no_improvement = 0

        # Update the patience counter
        no_improvement += 1

        # Check if the best solution has improved
        if no_improvement >= patience:
            break

        # Select the best individuals for elitism
        elites = elitism(population, fitness_scores, elitism_count)

        # Select parents for crossover and generate offspring
        parents = select_parents(population, fitness_scores,k)
        offspring = crossover(parents)

        # Apply mutation to the offspring
        mutate(offspring, mutation_rate, dataTable, fitness_scores)
        population = elites + sorted(offspring, key=lambda sol: evaluateSolution(dataTable, sol), reverse=True)[:population_size - elitism_count]

    return best_solution
