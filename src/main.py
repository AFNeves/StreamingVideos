from parser import *
from annealing import *

if __name__ == '__main__':
    graph = read_dataset("data/me_at_the_zoo.in")

    # Populate some caches with some videos for testing
    for caches in graph.caches:
        caches.videos.append(graph.videos[0])
        caches.videos.append(graph.videos[1])

    # Test the simulatedAnnealing function
    initial_temp = 100
    alpha = 0.95
    stopping_temp = 1

    best_solution = simulatedAnnealing(graph, initial_temp, alpha, stopping_temp)

    # Write the output for the best solution found
    write_output("output.txt", best_solution.caches)