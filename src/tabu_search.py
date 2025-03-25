import random
from copy import deepcopy

def evaluate_solution(graph, solution):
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

def create_random_solution(graph, cacheMinFill=0.8):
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

def generate_neighbors(graph, current_solution, num_neighbors=5):
    neighbors = []

    while len(neighbors) < num_neighbors:
        neighbor = deepcopy(current_solution)
        cache_ids = list(neighbor.keys())
        operation = random.randint(0, 2)

        if operation == 0:  # Swap
            cache_id1, cache_id2 = random.sample(cache_ids, 2)

            if neighbor[cache_id1] and neighbor[cache_id2]:
                video1 = random.choice(neighbor[cache_id1])
                video2 = random.choice(neighbor[cache_id2])

                video1_obj = next(vid for vid in graph.videos if vid.id == video1)
                video2_obj = next(vid for vid in graph.videos if vid.id == video2)

                cache1 = next(cache for cache in graph.caches if cache.id == cache_id1)
                cache2 = next(cache for cache in graph.caches if cache.id == cache_id2)

                space1 = cache1.capacity - sum(vid.size for vid in graph.videos if vid.id in neighbor[cache_id1]) + video1_obj.size - video2_obj.size
                space2 = cache2.capacity - sum(vid.size for vid in graph.videos if vid.id in neighbor[cache_id2]) + video2_obj.size - video1_obj.size

                if space1 >= 0 and space2 >= 0:
                    neighbor[cache_id1].remove(video1)
                    neighbor[cache_id1].append(video2)
                    neighbor[cache_id2].remove(video2)
                    neighbor[cache_id2].append(video1)

        elif operation == 1:  # Add
            cache_id = random.choice(cache_ids)
            cache = next(cache for cache in graph.caches if cache.id == cache_id)

            available_videos = [
                video.id
                for video in graph.videos
                if video.id not in neighbor[cache_id]
                and cache.capacity >= sum(graph.videos[vid_id].size for vid_id in neighbor[cache_id]) + video.size
            ]

            if available_videos:
                video_to_add = random.choice(available_videos)
                neighbor[cache_id].append(video_to_add)

        elif operation == 2:  # Remove
            cache_id = random.choice(cache_ids)

            if neighbor[cache_id]:
                video_to_remove = random.choice(neighbor[cache_id])
                neighbor[cache_id].remove(video_to_remove)

        neighbors.append(neighbor)

    return neighbors

def tabu_search(graph, max_iterations=100, tabu_list_size=10):
    current_solution = create_random_solution(graph)
    best_solution = current_solution.copy()
    best_score = evaluate_solution(graph, best_solution)
    tabu_list = []

    for _ in range(max_iterations):
        neighbors = generate_neighbors(graph, current_solution)
        best_neighbor = None
        best_neighbor_score = float('-inf')

        for neighbor in neighbors:
            if neighbor not in tabu_list:
                neighbor_score = evaluate_solution(graph, neighbor)
                if neighbor_score > best_neighbor_score:
                    best_neighbor = neighbor
                    best_neighbor_score = neighbor_score

        if best_neighbor is None:
            best_neighbor = min(neighbors, key=lambda neighbor: evaluate_solution(graph, neighbor))
            best_neighbor_score = evaluate_solution(graph, best_neighbor)

        if best_neighbor_score > best_score:
            best_solution = best_neighbor.copy()
            best_score = best_neighbor_score

        current_solution = best_neighbor.copy()
        tabu_list.append(current_solution)

        if len(tabu_list) > tabu_list_size:
            tabu_list.pop(0)

    return best_solution
