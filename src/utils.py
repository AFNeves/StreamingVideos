import random
from copy import deepcopy

def evaluateSolution(graph, solution):
    total_requests = 0
    total_saved_latency = 0

    for request in graph.requests:
        endpoint = graph.endpoints[request.endpoint]

        min_latency = endpoint.latency
        for cache_id, latency in endpoint.connections:
            if request.video in solution[cache_id]:
                min_latency = min(min_latency, latency)
                break

        total_saved_latency += (endpoint.latency - min_latency) * request.amount
        total_requests += request.amount

    return int((total_saved_latency / total_requests) * 1000)

def createRandomSolution(graph, cacheMinFill=0.8):
    solution = {}
    remaining_videos = [video.id for video in graph.videos]
    random.shuffle(remaining_videos)

    for cache in graph.caches:
        solution[cache.id] = []
        current_capacity = 0

        while True:
            video_id = remaining_videos[0]
            video_size = graph.videos[video_id].size

            if current_capacity + video_size <= cache.capacity:
                solution[cache.id].append(video_id)
                current_capacity += video_size
                remaining_videos.append(remaining_videos.pop(0))
            elif current_capacity < cache.capacity * cacheMinFill:
                remaining_videos.append(remaining_videos.pop(0))
            else:
                break

    return solution

def generateNeighbors(graph, current_solution, num_neighbors=5):
    neighbors = []

    for _ in range(num_neighbors):
        neighbor = deepcopy(current_solution)
        cache_ids = list(neighbor.keys())

        if len(cache_ids) >= 2:
            cache_id1, cache_id2 = random.sample(cache_ids, 2)

            if neighbor[cache_id1] and neighbor[cache_id2]:
                video1 = random.choice(neighbor[cache_id1])
                video2 = random.choice(neighbor[cache_id2])

                video1_obj = next(vid for vid in graph.videos if vid.id == video1)
                video2_obj = next(vid for vid in graph.videos if vid.id == video2)

                cache1 = next(cache for cache in graph.caches if cache.id == cache_id1)
                cache2 = next(cache for cache in graph.caches if cache.id == cache_id2)

                # Check capacity constraints
                space1 = cache1.capacity - sum(vid.size for vid in graph.videos if vid.id in neighbor[cache_id1]) + video1_obj.size - video2_obj.size
                space2 = cache2.capacity - sum(vid.size for vid in graph.videos if vid.id in neighbor[cache_id2]) + video2_obj.size - video1_obj.size

                if space1 >= 0 and space2 >= 0:
                    neighbor[cache_id1].remove(video1)
                    neighbor[cache_id1].append(video2)
                    neighbor[cache_id2].remove(video2)
                    neighbor[cache_id2].append(video1)

        neighbors.append(neighbor)

    return neighbors