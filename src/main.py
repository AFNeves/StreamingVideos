from IO import *
from tabu import *

if __name__ == '__main__':
    # Build the graph from the input file
    graph = read_dataset("data/me_at_the_zoo.in")

    # Test the simulatedAnnealing function
    iterations = 100
    tabu_size = 10
    num_neighbors = 5

    best_solution = tabu_search(graph, iterations, tabu_size)

    print(evaluate_solution(graph, best_solution))

    # Write the output for the best solution found
    # write_output("output.txt", best_solution.caches)
