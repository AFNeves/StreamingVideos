import time

from IO import *
from utils import *
from algorithms import *

# Available Datasets
datasets = ["../data/me_at_the_zoo.in",
            "../data/videos_worth_spreading.in",
            "../data/trending_today.in"]

# Active Dataset
activeDataset = 0

# Testing Parameters
iterations = [100, 1000, 5000, 10000]
ils_iterations = [10, 50, 100]
neighbors = [5, 10, 15]
alphas = [0.99, 0.95, 0.9]
initial_temps = [100, 200, 300]
stopping_temps = [10, 20, 30]
num_restarts = [1, 5, 10]
perturbations = [1, 3, 5]
tabu_sizes = [5, 10, 15]
firstAccept = [True, False]

# HillClimbing Test Runs
def testHillClimbing(dataTable):
    with open(f"../results/hillClimbing_{activeDataset}.txt", "w") as f:
        f.write("Testing Hill Climbing\n")
        for neighbor in neighbors:
            f.write("\nNumber of Neighbors: " + str(neighbor) + "\n")
            for n in range(1, 6):
                start = time.time()
                best_solution = hillClimbing(dataTable, createRandomSolution(dataTable), neighbor)
                end = time.time()
                f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")

# SimulatedAnnealing Test Runs
def testSimulatedAnnealing(dataTable):
    with open(f"../results/simulatedAnnealing_{activeDataset}.txt", "w") as f:
        f.write("Testing Simulated Annealing\n")
        for alpha in alphas:
            for initial_temp in initial_temps:
                for stopping_temp in stopping_temps:
                    f.write("\nAlpha: " + str(alpha))
                    f.write("\nInitial Temperature: " + str(initial_temp))
                    f.write("\nStopping Temperature: " + str(stopping_temp) + "\n")
                    for n in range(1, 6):
                        start = time.time()
                        best_solution = simulatedAnnealing(dataTable, createRandomSolution(dataTable), initial_temp, alpha, stopping_temp)
                        end = time.time()
                        f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")

# LocalSearch Test Runs
def testLocalSearch(dataTable):
    with open(f"../results/localSearch_{activeDataset}.txt", "w") as f:
        f.write("Testing Local Search\n")
        for flag in firstAccept:
            for iteration in iterations:
                for neighbor in neighbors:
                    f.write("\nFirst Accept: " + str(flag))
                    f.write("\nIterations: " + str(iteration))
                    f.write("\nNumber of Neighbors: " + str(neighbor) + "\n")
                    for n in range(1, 6):
                        start = time.time()
                        best_solution = local_search(dataTable, createRandomSolution(dataTable), iteration, neighbor, flag)
                        end = time.time()
                        f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")

# RandomRestartsLS Test Runs
def testRandomRestartsLS(dataTable):
    with open(f"../results/randomRestartsLS_{activeDataset}.txt", "w") as f:
        f.write("Testing Random Restarts LS\n")
        for flag in firstAccept:
            for iteration in iterations:
                for neighbor in neighbors:
                    for restarts in num_restarts:
                        f.write("\nFirst Accept: " + str(flag))
                        f.write("\nIterations: " + str(iteration))
                        f.write("\nNumber of Neighbors: " + str(neighbor))
                        f.write("\nNumber of Restarts: " + str(restarts) + "\n")
                        for n in range(1, 6):
                            start = time.time()
                            best_solution = local_search_random_restart(dataTable, restarts, iteration, neighbor, flag)
                            end = time.time()
                            f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")

# IteratedLocalSearch Test Runs
def testIteratedLocalSearch(dataTable):
    with open(f"../results/iteratedLS_{activeDataset}.txt", "w") as f:
        f.write("Testing Iterated Local Search\n")
        for ls_iteration in iterations:
            for ils_iteration in ils_iterations:
                for neighbor in neighbors:
                    for perturbation in perturbations:
                        f.write("\nLS Iterations: " + str(ls_iteration))
                        f.write("\nILS Iterations: " + str(ils_iteration))
                        f.write("\nNumber of Neighbors: " + str(neighbor))
                        f.write("\nNumber of Perturbations: " + str(perturbation) + "\n")
                        for n in range(1, 6):
                            start = time.time()
                            best_solution = iterated_local_search(dataTable, createRandomSolution(dataTable), ls_iteration, ils_iteration, neighbor, perturbation)
                            end = time.time()
                            f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")

# TabuSearch Test Runs
def testTabuSearch(dataTable):
    with open(f"../results/tabuSearch_{activeDataset}.txt", "w") as f:
        f.write("Testing Tabu Search\n")
        for iteration in iterations:
            for tabu_size in tabu_sizes:
                for neighbor in neighbors:
                    f.write("\nIterations: " + str(iteration))
                    f.write("\nTabu List Size: " + str(tabu_size))
                    f.write("\nNumber of Neighbors: " + str(neighbor) + "\n")
                    for n in range(1, 6):
                        start = time.time()
                        best_solution = tabu_search(dataTable, createRandomSolution(dataTable), iteration, tabu_size, neighbor)
                        end = time.time()
                        f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")

if __name__ == '__main__':
    # Create Testing Directory
    if not os.path.exists("../results"):
        os.makedirs("../results")

    # Load Dataset
    data = read_dataset(datasets[activeDataset])

    # Test Iterated Local Search
    testTabuSearch(data)
