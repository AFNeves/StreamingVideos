import os
import time

from utils import *
from classes import *
from algorithms import *

def write_output(path, solution):
    if not os.path.exists("../output"):
        os.makedirs("../output")

    path = "../output/" + path

    if os.path.exists(path):
        open(path, 'w').close()

    with open(path, 'w') as f:
        f.write(str(sum(1 for videos in solution.values() if len(videos) > 0)) + "\n")
        for cacheID, videos in solution.items():
            f.write(str(cacheID) + " " + " ".join([str(video) for video in videos]) + "\n")

def read_dataset(path):
    # Read the file and store the data
    with open(path, 'r') as f:
        # Dataset Parameters
        nVideos, nEndpoints, nRequests, nCaches, sCaches = [int(i) for i in f.readline().split(" ")]

        # Videos
        videos = [Video(i, int(s), [], []) for i, s in enumerate(f.readline().split(" "))]

        # Caches
        caches = [Cache(i, sCaches, [], []) for i in range(nCaches)]

        # Endpoints
        endpoints = []
        for e in range(nEndpoints):
            LD, K = [int(i) for i in f.readline().split(" ")]

            # Connected Caches
            connections = []
            for c in range(K):
                cacheID, cacheLatency = [int(i) for i in f.readline().split(" ")]
                connections.append((cacheID, cacheLatency))
                caches[cacheID].endpoints.append((e, cacheLatency))

            endpoints.append(Endpoint(e, LD, connections, []))

        # Requests
        requests = []
        for r in range(nRequests):
            RV, RE, RN = [int(i) for i in f.readline().split(" ")]
            videos[RV].requests.append(r)
            endpoints[RE].requests.append(r)
            requests.append(Request(r, RV, RE, RN))

    # Build the Graph with the stored data

    return DataTable(
        # Dataset Parameters
        nVideos, nEndpoints, nRequests, nCaches, sCaches,
        # Dataset Objects
        videos, caches, requests, endpoints
    )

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

    # ----- Genetic Search -----

    start = time.time()

    genetic_best_solution = genetic_algorithm(graph)

    end = time.time()
    print("Genetic Algorithm Score: " + str(evaluateSolution(graph, genetic_best_solution)))
    print("Genetic Algorithm Duration: " + str(round(end - start, 2)) + " seconds\n")

    print("Outputting best solution to file...")
    write_output("solution.txt", tabu_best_solution)

    print("Local Search Score: " + str(evaluateSolution(graph, local_search_best_solution)))
    print("Local Search Duration: " + str(round(end - start, 2)) + " seconds")

