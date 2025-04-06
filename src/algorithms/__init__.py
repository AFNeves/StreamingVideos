# Importing Climbing-based algorithms
from .hill_climbing import hillClimbing
from .annealing import simulatedAnnealing
# Importing LS-based algorithms
from .tabu_search import tabu_search
from .iterated_local_search import iterated_local_search
from .local_search import local_search, local_search_random_restart
# Importing Genetic algorithm
from .genetic_algorithm import genetic_algorithm
from .genetic import genetic_algorithm

print("Algorithms Module Loaded")
