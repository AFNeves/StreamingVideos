import os
import time
# import interface

from utils import *
from classes import *
from algorithms import *

def write_output(path, caches):
    if not os.path.exists("../output"):
        os.makedirs("../output")

    path = "output/" + path

    if os.path.exists(path):
        open(path, 'w').close()

    usedCaches = []
    for cache in caches:
        if len(cache.videos) > 0:
            usedCaches.append(cache.id)

    with open(path, 'w') as f:
        f.write(str(len(usedCaches)) + "\n")
        for cacheID in usedCaches:
            f.write(str(cacheID) + " " + " ".join([str(video.id) for video in caches[cacheID].videos]) + "\n")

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

    return Graph(
        # Dataset Parameters
        nVideos, nEndpoints, nRequests, nCaches, sCaches,
        # Dataset Objects
        videos, caches, requests, endpoints
    )

if __name__ == '__main__':
    # Start the GUI
    # interface.window.mainloop()

    # Build the graph from the input file
    graph = read_dataset("../data/me_at_the_zoo.in")

    # ----- Simulated Annealing -----

    start = time.time()

    annealing_best_solution = simulatedAnnealing(graph)

    end = time.time()

    print("Simulated Annealing Score: " + str(evaluateSolution(graph, annealing_best_solution)))
    print("Simulated Annealing Duration: " + str(round(end - start, 2)) + " seconds")

    # ----- Tabu Search -----

    iterations = 100
    tabu_size = 10
    num_neighbors = 5

    start = time.time()

    best_solution = tabu_search(graph, iterations, tabu_size)

    end = time.time()

    print("Tabu Search Score: " + str(evaluateSolution(graph, best_solution)))
    print("Tabu Search Duration: " + str(round(end - start, 2)) + " seconds")

    # ----- Hill Climbing -----

    start = time.time()

    hill_climbing_best_solution = hillClimbing(graph)

    end = time.time()

    print("Hill Climbing Score: " + str(evaluateSolution(graph, hill_climbing_best_solution)))
    print("Hill Climbing Duration: " + str(round(end - start, 2)) + " seconds")

    # ----- Local Search -----

    start = time.time()

    local_search_best_solution = local_search(graph)

    end = time.time()

    print("Local Search Score: " + str(evaluateSolution(graph, local_search_best_solution)))
    print("Local Search Duration: " + str(round(end - start, 2)) + " seconds")

    # ----- Genetic Search -----

    start = time.time()

    genetic_best_solution = genetic_algorithm(graph)

    end = time.time()
    print("Genetic Algorithm Score: " + str(evaluateSolution(graph, genetic_best_solution)))
    print("Genetic Algorithm Duration: " + str(round(end - start, 2)) + " seconds")