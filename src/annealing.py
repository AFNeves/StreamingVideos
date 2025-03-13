from parser import *
import math
import random
import copy

def objectiveFunction(graph):
    total_time_saved = 0
    total_requests = 0
    for request in graph.requests:
        endpoint = graph.endpoints[request.endpoint]
        video = graph.videos[request.video]
        data_center_latency = endpoint.latency
        min_cache_latency = data_center_latency
        
        for cache_id, cache_latency in endpoint.connections:
            if video in graph.caches[cache_id].videos:
                min_cache_latency = min(min_cache_latency, cache_latency)
        
        total_time_saved += (data_center_latency - cache_latency) * request.amount
        total_requests += request.amount

    return (total_time_saved / total_requests) * 1000 if total_requests > 0 else 0


def generateNeighbour(graph):
    new_graph = copy.deepcopy(graph);

    cache1, cache2 = random.sample(new_graph.caches, 2)

    if cache1 and cache2: # Ensure the graph has at least 2 caches
        video1 = random.choice(cache1.videos)
        video2 = random.choice(cache2.videos)

        # Swap 2 videos between caches
        cache1.videos.remove(video1)
        cache2.videos.remove(video2)
        cache1.videos.append(video2)
        cache2.videos.append(video1)
    
    return new_graph


def simulatedAnnealing(graph, initial_temp, alpha, stopping_temp):
    current_solution = graph
    current_temp = initial_temp
    best_solution = current_solution
    best_score = objectiveFunction(current_solution)

    while current_temp > stopping_temp:
        neighbour = generateNeighbour(current_solution)
        current_score = objectiveFunction(current_solution)
        neighbour_score = objectiveFunction(neighbour)

        if (neighbour_score > current_score):
            current_solution = neighbour
            if neighbour_score > best_solution:
                best_solution = neighbour
                best_score = neighbour_score
        
        else:
            acceptance_probability = math.exp((neighbour_score - current_score) / current_temp)
            if random.random() < acceptance_probability:
                current_solution = neighbour
        
        current_temp *= alpha
        
    return best_solution