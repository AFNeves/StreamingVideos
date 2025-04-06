import time

from src.IO import *
from src.utils import *
from src.algorithms import *

# Available Datasets
datasets = ["../data/me_at_the_zoo.in",
            "../data/videos_worth_spreading.in",
            "../data/trending_today.in",
            "../data/kittens.in"]

# Active Dataset
activeDataset = 0

# Testing Parameters
iterations = [100, 1000, 5000, 10000]
ils_iterations = [10, 50, 100]
neighbors = [5, 10, 15]
alphas = [0.99, 0.95, 0.9]
initial_temps = [100, 200, 300]
stopping_temps = [10, 20, 30]
num_restarts = [10, 15, 20]
perturbations = [3, 5, 7]
tabu_sizes = [5, 10, 15]
population_sizes = [50, 100, 150]
generations_list = [100, 500, 1000]
mutation_rates = [0.01, 0.05, 0.1]
elitism_percentages = [1, 5, 10]
firstAccept = [True, False]

# HillClimbing Test Runs
def testHillClimbing(dataTable):
    doneRuns = 0
    totalRuns = len(neighbors) * 5
    print("\nHill Climbing")
    with open(f"../test/results/run_{activeDataset}/hillClimbing.txt", "w") as f:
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
    with open(f"../test/results/run_{activeDataset}/simulatedAnnealing.txt", "w") as f:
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
    with open(f"../test/results/run_{activeDataset}/localSearch.txt", "w") as f:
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
    with open(f"../test/results/run_{activeDataset}/randomRestartsLS.txt", "w") as f:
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
    with open(f"../test/results/run_{activeDataset}/iteratedLS.txt", "w") as f:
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
    with open(f"../test/results/run_{activeDataset}/tabuSearch.txt", "w") as f:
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

# GeneticAlgorithm Test Runs
def testGeneticAlgorithm(dataTable):
    doneRuns = 0
    totalRuns = len(population_sizes) * len(generations_list) * len(mutation_rates) * len(elitism_percentages) * 5
    print("\nGenetic Algorithm")
    with open(f"../test/results/run_{activeDataset}/geneticAlgorithm.txt", "w") as f:
        f.write("Testing Genetic Algorithm\n")
        for population in population_sizes:
            for generation in generations_list:
                for mutation in mutation_rates:
                    for e in elitism_percentages:
                        f.write("\nPopulation Size: " + str(population))
                        f.write("\nGenerations: " + str(generation))
                        f.write("\nMutation Rate: " + str(mutation))
                        f.write("\nElitism Percentage: " + str(e) + "\n")
                        print(int((doneRuns / totalRuns) * 100), end=" ")
                        doneRuns += 5
                        for n in range(1, 6):
                            start = time.time()
                            best_solution = genetic_algorithm(dataTable, population, generation, mutation, e)
                            end = time.time()
                            f.write(str(n) + " " + str(evaluateSolution(dataTable, best_solution)) + " " + str(round(end - start, 3)) + "\n")
    print(100)

# Main Function
if __name__ == '__main__':
    # Create Testing Directory
    if not os.path.exists("../test/results"):
        os.makedirs("../test/results")

    # Test Algorithms
    for i in range(len(datasets)):
        # Print Dataset Name
        print(f"\nTesting Dataset: {datasets[i]}")
        # Set Active Dataset
        activeDataset = i
        # Load Dataset
        data = read_dataset(datasets[activeDataset])
        # Create Results Directory
        if not os.path.exists(f"../test/results/run_{activeDataset}"):
            os.makedirs(f"../test/results/run_{activeDataset}")
        # Test Algorithms
        testHillClimbing(data)
        testSimulatedAnnealing(data)
        testLocalSearch(data)
        testRandomRestartsLS(data)
        testIteratedLocalSearch(data)
        testTabuSearch(data)
        testGeneticAlgorithm(data)

    print("\nDone")
