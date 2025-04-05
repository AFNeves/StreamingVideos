import time

from IO import *
from utils import *
from algorithms import *

# Available Datasets
datasets = ["../data/me_at_the_zoo.in",
            "../data/videos_worth_spreading.in",
            "../data/trending_today.in",
            "../data/kittens.in"]

# Active Dataset
activeDataset = 0

# Testing Parameters
iterations = [500, 5000, 25000, 50000]
ils_iterations = [25, 100, 250]
neighbors = [10, 25, 50]
alphas = [0.999, 0.995, 0.99]
initial_temps = [500, 1000, 2000]
stopping_temps = [50, 100, 200]
num_restarts = [25, 50, 100]
perturbations = [5, 10, 15]
tabu_sizes = [15, 30, 50]
firstAccept = [True, False]

# HillClimbing Test Runs
def testHillClimbing(dataTable):
    doneRuns = 0
    totalRuns = len(neighbors) * 5
    print("\nHill Climbing")
    with open(f"../results/{activeDataset}/hillClimbing.txt", "w") as f:
        f.write("Testing Hill Climbing\n")
        for neighbor in neighbors:
            f.write("\nNumber of Neighbors: " + str(neighbor) + "\n")
            print(int((doneRuns / totalRuns) * 100), end=" ")
            doneRuns += 5
            for n in range(1, 6):
                start = time.time()
                best_solution = hillClimbing(dataTable, createRandomSolution(dataTable), neighbor)
                end = time.time()
                f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")
    print(100)

# SimulatedAnnealing Test Runs
def testSimulatedAnnealing(dataTable):
    doneRuns = 0
    totalRuns = len(alphas) * len(initial_temps) * len(stopping_temps) * 5
    print("\nSimulated Annealing")
    with open(f"../results/{activeDataset}/simulatedAnnealing.txt", "w") as f:
        f.write("Testing Simulated Annealing\n")
        for alpha in alphas:
            for initial_temp in initial_temps:
                for stopping_temp in stopping_temps:
                    f.write("\nAlpha: " + str(alpha))
                    f.write("\nInitial Temperature: " + str(initial_temp))
                    f.write("\nStopping Temperature: " + str(stopping_temp) + "\n")
                    print(int((doneRuns / totalRuns) * 100), end=" ")
                    doneRuns += 5
                    for n in range(1, 6):
                        start = time.time()
                        best_solution = simulatedAnnealing(dataTable, createRandomSolution(dataTable), initial_temp, alpha, stopping_temp)
                        end = time.time()
                        f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")
    print(100)

# LocalSearch Test Runs
def testLocalSearch(dataTable):
    doneRuns = 0
    totalRuns = len(firstAccept) * len(iterations) * len(neighbors) * 5
    print("\nLocal Search")
    with open(f"../results/{activeDataset}/localSearch.txt", "w") as f:
        f.write("Testing Local Search\n")
        for flag in firstAccept:
            for iteration in iterations:
                for neighbor in neighbors:
                    f.write("\nFirst Accept: " + str(flag))
                    f.write("\nIterations: " + str(iteration))
                    f.write("\nNumber of Neighbors: " + str(neighbor) + "\n")
                    print(int((doneRuns / totalRuns) * 100), end=" ")
                    doneRuns += 5
                    for n in range(1, 6):
                        start = time.time()
                        best_solution = local_search(dataTable, createRandomSolution(dataTable), iteration, neighbor, flag)
                        end = time.time()
                        f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")
    print(100)

# RandomRestartsLS Test Runs
def testRandomRestartsLS(dataTable):
    doneRuns = 0
    totalRuns = len(firstAccept) * len(iterations) * len(neighbors) * len(num_restarts) * 5
    print("\nRandom Restarts LS")
    with open(f"../results/{activeDataset}/randomRestartsLS.txt", "w") as f:
        f.write("Testing Random Restarts LS\n")
        for flag in firstAccept:
            for iteration in iterations:
                for neighbor in neighbors:
                    for restarts in num_restarts:
                        f.write("\nFirst Accept: " + str(flag))
                        f.write("\nIterations: " + str(iteration))
                        f.write("\nNumber of Neighbors: " + str(neighbor))
                        f.write("\nNumber of Restarts: " + str(restarts) + "\n")
                        print(int((doneRuns / totalRuns) * 100), end=" ")
                        doneRuns += 5
                        for n in range(1, 6):
                            start = time.time()
                            best_solution = local_search_random_restart(dataTable, restarts, iteration, neighbor, flag)
                            end = time.time()
                            f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")
    print(100)

# IteratedLocalSearch Test Runs
def testIteratedLocalSearch(dataTable):
    doneRuns = 0
    totalRuns = len(iterations) * len(ils_iterations) * len(neighbors) * len(perturbations) * 5
    print("\nIterated Local Search")
    with open(f"../results/{activeDataset}/iteratedLS.txt", "w") as f:
        f.write("Testing Iterated Local Search\n")
        for ls_iteration in iterations:
            for ils_iteration in ils_iterations:
                for neighbor in neighbors:
                    for perturbation in perturbations:
                        f.write("\nLS Iterations: " + str(ls_iteration))
                        f.write("\nILS Iterations: " + str(ils_iteration))
                        f.write("\nNumber of Neighbors: " + str(neighbor))
                        f.write("\nNumber of Perturbations: " + str(perturbation) + "\n")
                        print(int((doneRuns / totalRuns) * 100), end=" ")
                        doneRuns += 5
                        for n in range(1, 6):
                            start = time.time()
                            best_solution = iterated_local_search(dataTable, createRandomSolution(dataTable), ls_iteration, ils_iteration, neighbor, perturbation)
                            end = time.time()
                            f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")
    print(100)

# TabuSearch Test Runs
def testTabuSearch(dataTable):
    doneRuns = 0
    totalRuns = len(iterations) * len(tabu_sizes) * len(neighbors) * 5
    print("\nTabu Search")
    with open(f"../results/{activeDataset}/tabuSearch.txt", "w") as f:
        f.write("Testing Tabu Search\n")
        for iteration in iterations:
            for tabu_size in tabu_sizes:
                for neighbor in neighbors:
                    f.write("\nIterations: " + str(iteration))
                    f.write("\nTabu List Size: " + str(tabu_size))
                    f.write("\nNumber of Neighbors: " + str(neighbor) + "\n")
                    print(int((doneRuns / totalRuns) * 100), end=" ")
                    doneRuns += 5
                    for n in range(1, 6):
                        start = time.time()
                        best_solution = tabu_search(dataTable, createRandomSolution(dataTable), iteration, tabu_size, neighbor)
                        end = time.time()
                        f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")
    print(100)

# Main Function
if __name__ == '__main__':
    # Create Testing Directory
    if not os.path.exists("../results"):
        os.makedirs("../results")

    # Test Algorithms
    for i in range(len(datasets)):
        # Print Dataset Name
        print(f"\nTesting Dataset: {datasets[i]}")
        # Set Active Dataset
        activeDataset = i
        # Load Dataset
        data = read_dataset(datasets[activeDataset])
        # Create Results Directory
        if not os.path.exists(f"../results/{activeDataset}"):
            os.makedirs(f"../results/{activeDataset}")
        # Test Algorithms
        testHillClimbing(data)
        testSimulatedAnnealing(data)
        testLocalSearch(data)
        testRandomRestartsLS(data)
        testIteratedLocalSearch(data)
        testTabuSearch(data)

    print("\nDone")
