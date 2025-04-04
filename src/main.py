import os
import time

from IO import *
from utils import *
from algorithms import *

if __name__ == '__main__':
    # Start the GUI
    # interface.window.mainloop()

    # ----- Starting Parameters -----

    # General Parameters
    iterations = 1000
    num_neighbors = 10

    # Simulated Annealing
    alpha = 0.99
    initial_temp = 100
    stopping_temp = 10

    # LS w/ Random Restarts
    num_restarts = 10

    # Iterated Local Search
    perturbation = 3

    # Tabu Search
    tabu_size = 10

    # Read Dataset
    graph = read_dataset("../data/me_at_the_zoo.in")

    # Generate Initial Solution
    initial_solution = createRandomSolution(graph)

    # ----- Hill Climbing -----

    start = time.time()

    hill_climbing_best_solution = hillClimbing(graph, initial_solution, num_neighbors)

    end = time.time()

    print("Hill Climbing Score: " + str(evaluateSolution(graph, hill_climbing_best_solution)))
    print("Hill Climbing Duration: " + str(round(end - start, 2)) + " seconds\n")

    # ----- Simulated Annealing -----

    start = time.time()

    annealing_best_solution = simulatedAnnealing(graph, initial_solution, initial_temp, alpha, stopping_temp)

    end = time.time()

    print("Simulated Annealing Score: " + str(evaluateSolution(graph, annealing_best_solution)))
    print("Simulated Annealing Duration: " + str(round(end - start, 2)) + " seconds\n")

    # ----- Local Search -----

    start = time.time()

    local_search_best_solution = local_search(graph, initial_solution, iterations, num_neighbors)

    end = time.time()

    print("Local Search Score: " + str(evaluateSolution(graph, local_search_best_solution)))
    print("Local Search Duration: " + str(round(end - start, 2)) + " seconds\n")

    # ----- Local Search -----

    start = time.time()

    ls_rr_best_solution = local_search_random_restart(graph, num_restarts, iterations, num_neighbors)

    end = time.time()

    print("LS w/ Random Restarts Score: " + str(evaluateSolution(graph, ls_rr_best_solution)))
    print("LS w/ Random Restarts Duration: " + str(round(end - start, 2)) + " seconds\n")

    # ----- Iterated Local Search -----

    start = time.time()

    ils_best_solution = iterated_local_search(graph, initial_solution, iterations, iterations, num_neighbors, perturbation)

    end = time.time()

    print("Iterated Local Search Score: " + str(evaluateSolution(graph, ils_best_solution)))
    print("Iterated Local Search Duration: " + str(round(end - start, 2)) + " seconds\n")

    # ----- Tabu Search -----

    start = time.time()

    tabu_best_solution = tabu_search(graph, initial_solution, iterations, tabu_size, num_neighbors)

    end = time.time()

    print("Tabu Search Score: " + str(evaluateSolution(graph, tabu_best_solution)))
    print("Tabu Search Duration: " + str(round(end - start, 2)) + " seconds\n")

    print("Outputting best solution to file...")
    write_output("solution.txt", tabu_best_solution)
