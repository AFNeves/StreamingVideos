import math
import random

from copy import deepcopy

def evaluateSolution(dataTable, solution):
    """
    Evaluates the solution by calculating the total saved latency for all requests.

    Args:
        dataTable: A data structure containing all the data parsed from the input file.
        solution: The current solution represented as a dictionary where keys are cache IDs and values are lists of video IDs.

    Returns:
        The score of the solution as an integer.
    """

    # Initialize algorithm variables
    total_requests = 0
    total_saved_latency = 0

    for request in dataTable.requests:
        # Fetch the endpoint entity for the current request
        endpoint = dataTable.endpoints[request.endpoint]

        # Calculate the minimum latency for the current request
        min_latency = endpoint.latency
        for cache_id, latency in endpoint.connections:
            if request.video in solution[cache_id]:
                min_latency = min(min_latency, latency)

        # Calculate the saved latency
        total_saved_latency += (endpoint.latency - min_latency) * request.amount
        total_requests += request.amount

    return int((total_saved_latency / total_requests) * 1000)

def createRandomSolution(dataTable, cacheMinFill=0.8):
    """
    Creates a random solution for the given data table.
    The solution is represented as a dictionary where keys are cache IDs and values are lists of video IDs.

    Args:
        dataTable: A data structure containing all the data parsed from the input file.
        cacheMinFill: The minimum fill ratio for each cache.

    Returns:
        A dictionary representing the random solution.
    """

    # Initialize the solution dictionary, get all video IDs, and shuffle them
    solution = {}
    remaining_videos = [video.id for video in dataTable.videos]
    random.shuffle(remaining_videos)

    for cache in dataTable.caches:
        solution[cache.id] = []
        current_capacity = 0

        while True:
            # Get the next video ID and its size
            video_id = remaining_videos[0]
            video_size = dataTable.videos[video_id].size

            # Check if the video can fit in the cache
            if current_capacity + video_size <= cache.capacity:
                solution[cache.id].append(video_id)
                current_capacity += video_size
                remaining_videos.append(remaining_videos.pop(0))
            # Check if the cache is below the minimum fill ratio
            elif current_capacity < cache.capacity * cacheMinFill:
                remaining_videos.append(remaining_videos.pop(0))
            # If the cache is above the minimum fill ratio, break the loop
            else:
                break

    return solution

def generateNeighbors(dataTable, current_solution, num_neighbors=5):
    """
    Generates a list of neighboring solutions by perturbing the current solution.

    Args:
        dataTable: A data structure containing all the data parsed from the input file.
        current_solution: The current solution represented as a dictionary where keys are cache IDs and values are lists of video IDs.
        num_neighbors: The number of neighboring solutions to generate.

    Returns:
        A list of neighboring solutions.
    """

    # Initialize the neighbors list
    neighbors = []

    # Generate a number of neighbors by perturbing the current solution
    while len(neighbors) < num_neighbors:
        neighbors.append(generatePerturbation(dataTable, deepcopy(current_solution), 1))

    return neighbors

def generatePerturbation(dataTable, solution, perturbation_strength=2):
    """
    Generates a perturbation of the current solution by randomly swapping, adding, or removing videos from the caches.

    Args:
        dataTable: A data structure containing all the data parsed from the input file.
        solution: The current solution represented as a dictionary where keys are cache IDs and values are lists of video IDs.
        perturbation_strength: The strength of the perturbation, indicating how many changes to make.

    Returns:
        A dictionary representing the perturbed solution.
    """

    # Fetch the cache IDs from the solution
    cache_ids = list(solution.keys())

    while perturbation_strength != 0:
        # Randomly select an operation: swap, add, or remove
        operation = random.randint(0, 2)

        if operation == 0:  # Swap
            # Select two random cache IDs
            cache_id1, cache_id2 = random.sample(cache_ids, 2)

            # Check if both caches have videos
            if solution[cache_id1] and solution[cache_id2]:
                # Select two random videos from the caches
                video1 = random.choice(solution[cache_id1])
                video2 = random.choice(solution[cache_id2])

                # Check if the videos are different, continue if they are the same
                if video1 == video2: continue

                # Fetch the video entities
                video1_obj = next(video for video in dataTable.videos if video.id == video1)
                video2_obj = next(video for video in dataTable.videos if video.id == video2)

                # Fetch the cache entities
                cache1 = next(cache for cache in dataTable.caches if cache.id == cache_id1)
                cache2 = next(cache for cache in dataTable.caches if cache.id == cache_id2)

                # Calculate the available space in both caches after swapping
                space1 = cache1.capacity - sum(vid.size for vid in dataTable.videos if
                                               vid.id in solution[cache_id1]) + video1_obj.size - video2_obj.size
                space2 = cache2.capacity - sum(vid.size for vid in dataTable.videos if
                                               vid.id in solution[cache_id2]) + video2_obj.size - video1_obj.size

                # If both caches have enough space, perform the swap
                if space1 >= 0 and space2 >= 0:
                    solution[cache_id1].remove(video1)
                    solution[cache_id1].append(video2)
                    solution[cache_id2].remove(video2)
                    solution[cache_id2].append(video1)
                    perturbation_strength -= 1

        elif operation == 1:  # Add
            # Select a random cache ID and fetch corresponding cache entity
            cache_id = random.choice(cache_ids)
            cache = next(cache for cache in dataTable.caches if cache.id == cache_id)

            # Search for the videos that are not already in the cache and can fit
            available_videos = [
                video.id
                for video in dataTable.videos
                if video.id not in solution[cache_id]
                   and cache.capacity >= sum(dataTable.videos[vid_id].size for vid_id in solution[cache_id]) + video.size
            ]

            # If there are available videos, randomly select one and add it to the cache
            if available_videos:
                video_to_add = random.choice(available_videos)
                solution[cache_id].append(video_to_add)
                perturbation_strength -= 1

        elif operation == 2:  # Remove
            # Select a random cache ID and fetch corresponding cache entity
            cache_id = random.choice(cache_ids)

            # Remove a random video from the cache if it has any
            if solution[cache_id]:
                video_to_remove = random.choice(solution[cache_id])
                solution[cache_id].remove(video_to_remove)
                perturbation_strength -= 1

    return solution

# Genetic Algorithm Utility Functions

#Make k adaptive so higher pressure in later generations and lower in earlier generations
def adaptive_k(gen_number, max_gens, pop_size):
    start_k = 2
    end_k = int(pop_size * 0.15)
    return int(start_k + (end_k - start_k) * (gen_number / max_gens))

#Tournament Selection
def select_parents(population, fitness_scores,k=3):
    selected = []
    for _ in range(len(population)):
        tournament = random.sample(list(zip(population, fitness_scores)), k)
        winner = max(tournament, key=lambda x: x[1])[0]
        selected.append(winner)
    return selected

def crossover(parents):
    offspring = []
    for i in range(0, len(parents), 2):
        if i + 1 < len(parents):
            parent1, parent2 = parents[i], parents[i + 1]
            split = random.randint(0, len(parent1))
            child1 = {**parent1, **{k: parent2[k] for k in list(parent2.keys())[split:]}}
            child2 = {**parent2, **{k: parent1[k] for k in list(parent1.keys())[split:]}}
            offspring.extend([child1, child2])
    return offspring

def mutate(population, mutation_rate, graph, fitness_scores):
    max_fitness = max(fitness_scores) if fitness_scores else 1

    for i, solution in enumerate(population):
        adaptive_rate = mutation_rate * (1 - fitness_scores[i] / max_fitness)
        if random.random() < adaptive_rate:
            cache_id = random.choice(list(solution.keys()))

            if random.random() < 0.5 and graph.videos:
                available_videos = [
                    v.id for v in graph.videos if v.id not in solution[cache_id]
                ]
                if available_videos:
                    video_id = random.choice(available_videos)
                    solution[cache_id].append(video_id)

            elif solution[cache_id]:
                solution[cache_id].pop(random.randint(0, len(solution[cache_id]) - 1))

def elitism(population, fitness_scores, elitism_count):
    elite_indices = sorted(range(len(fitness_scores)), key=lambda i: fitness_scores[i], reverse=True)[:elitism_count]
    elites = [population[i] for i in elite_indices]
    return elites
