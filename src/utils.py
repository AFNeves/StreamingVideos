import random

from copy import deepcopy

def evaluateSolution(dataTable, solution):
    total_requests = 0
    total_saved_latency = 0

    for request in dataTable.requests:
        endpoint = dataTable.endpoints[request.endpoint]

        min_latency = endpoint.latency
        for cache_id, latency in endpoint.connections:
            if request.video in solution[cache_id]:
                min_latency = min(min_latency, latency)

        total_saved_latency += (endpoint.latency - min_latency) * request.amount
        total_requests += request.amount

    return int((total_saved_latency / total_requests) * 1000)

def createRandomSolution(dataTable, cacheMinFill=0.6):
    solution = {}
    remaining_videos = [video.id for video in dataTable.videos]
    random.shuffle(remaining_videos)

    for cache in dataTable.caches:
        solution[cache.id] = []
        current_capacity = 0

        while True:
            video_id = remaining_videos[0]
            video_size = dataTable.videos[video_id].size

            if current_capacity + video_size <= cache.capacity:
                solution[cache.id].append(video_id)
                current_capacity += video_size
                remaining_videos.append(remaining_videos.pop(0))
            elif current_capacity < cache.capacity * cacheMinFill:
                remaining_videos.append(remaining_videos.pop(0))
            else:
                break

    return solution

def generateNeighbors(dataTable, current_solution, num_neighbors=5):
    neighbors = []

    while len(neighbors) < num_neighbors:
        neighbors.append(generatePerturbation(dataTable, deepcopy(current_solution), 1))

    return neighbors

def generatePerturbation(dataTable, solution, perturbation_strength=2):
    cache_ids = list(solution.keys())

    while perturbation_strength != 0:
        operation = random.randint(0, 2)

        if operation == 0:  # Swap
            cache_id1, cache_id2 = random.sample(cache_ids, 2)

            if solution[cache_id1] and solution[cache_id2]:
                video1 = random.choice(solution[cache_id1])
                video2 = random.choice(solution[cache_id2])

                if video1 == video2: continue

                video1_obj = next(video for video in dataTable.videos if video.id == video1)
                video2_obj = next(video for video in dataTable.videos if video.id == video2)

                cache1 = next(cache for cache in dataTable.caches if cache.id == cache_id1)
                cache2 = next(cache for cache in dataTable.caches if cache.id == cache_id2)

                space1 = cache1.capacity - sum(vid.size for vid in dataTable.videos if
                                               vid.id in solution[cache_id1]) + video1_obj.size - video2_obj.size
                space2 = cache2.capacity - sum(vid.size for vid in dataTable.videos if
                                               vid.id in solution[cache_id2]) + video2_obj.size - video1_obj.size

                if space1 >= 0 and space2 >= 0:
                    solution[cache_id1].remove(video1)
                    solution[cache_id1].append(video2)
                    solution[cache_id2].remove(video2)
                    solution[cache_id2].append(video1)
                    perturbation_strength -= 1

        elif operation == 1:  # Add
            cache_id = random.choice(cache_ids)
            cache = next(cache for cache in dataTable.caches if cache.id == cache_id)

            available_videos = [
                video.id
                for video in dataTable.videos
                if video.id not in solution[cache_id]
                   and cache.capacity >= sum(dataTable.videos[vid_id].size for vid_id in solution[cache_id]) + video.size
            ]

            if available_videos:
                video_to_add = random.choice(available_videos)
                solution[cache_id].append(video_to_add)
                perturbation_strength -= 1

        elif operation == 2:  # Remove
            cache_id = random.choice(cache_ids)

            if solution[cache_id]:
                video_to_remove = random.choice(solution[cache_id])
                solution[cache_id].remove(video_to_remove)
                perturbation_strength -= 1

    return solution
