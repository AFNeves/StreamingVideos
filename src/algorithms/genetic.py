from src.utils import createRandomSolution, evaluateSolution, select_parents, crossover, mutate, elitism , adaptive_k


def genetic_algorithm(graph, population_size=50, generations=100, mutation_rate=0.1, elitism_percentage=1):
    population = [createRandomSolution(graph) for _ in range(population_size)]
    elitism_count = int(population_size * elitism_percentage / 100)

    patience = generations * 0.4
    no_improvement = 0
    best_fitness = 0
    best_solution = None


    for generation in range(generations):

        k = adaptive_k(generation, generations, population_size)

        fitness_scores = [evaluateSolution(graph, solution) for solution in population]

        for i, fitness in enumerate(fitness_scores):
            if fitness > best_fitness:
                best_fitness = fitness
                best_solution = population[i]
                no_improvement = 0
            else:
                no_improvement += 1

        if no_improvement >= patience:
            break

        elites = elitism(population, fitness_scores, elitism_count)

        parents = select_parents(population, fitness_scores,k)
        offspring = crossover(parents)

        mutate(offspring, mutation_rate, graph,fitness_scores)

        population = elites + sorted(offspring, key=lambda sol: evaluateSolution(graph, sol), reverse=True)[:population_size - elitism_count]

    return best_solution


#Alternative of O(nlogn)

#elite_indices = sorted(range(len(fitness_scores)), key=lambda i: fitness_scores[i], reverse=True)[:elitism_count]
#elites = [population[i] for i in elite_indices]