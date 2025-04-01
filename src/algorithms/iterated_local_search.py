from .local_search import *

def iterated_local_search(graph, initial_solution=None, max_iterations=100, perturbation_strength=2):
    current_solution = createRandomSolution(graph) if initial_solution is None else initial_solution
    best_solution = deepcopy(current_solution)
    best_score = evaluateSolution(graph, best_solution)

    for _ in range(max_iterations):
        local_optimum = local_search(graph, deepcopy(current_solution), max_iterations // 5)  # Local search

        local_optimum_score = evaluateSolution(graph, local_optimum)

        if local_optimum_score > best_score:
            best_solution = deepcopy(local_optimum)
            best_score = local_optimum_score

        perturbed_solution = perturb_solution(graph, deepcopy(local_optimum), perturbation_strength) #Perturbation

        current_solution = perturbed_solution

    return best_solution

def perturb_solution(graph, solution, strength):
    perturbed_solution = deepcopy(solution)
    cache_ids = list(perturbed_solution.keys())

    for _ in range(strength):
        operation = random.randint(0, 2)  # 0: swap, 1: add, 2: remove
        if len(cache_ids) >= 2:
            if operation == 0:  # Swap
                cache_id1, cache_id2 = random.sample(cache_ids, 2)
                if perturbed_solution[cache_id1] and perturbed_solution[cache_id2]:
                    video1 = random.choice(perturbed_solution[cache_id1])
                    video2 = random.choice(perturbed_solution[cache_id2])
                    video1_obj = next(vid for vid in graph.videos if vid.id == video1)
                    video2_obj = next(vid for vid in graph.videos if vid.id == video2)
                    cache1 = next(cache for cache in graph.caches if cache.id == cache_id1)
                    cache2 = next(cache for cache in graph.caches if cache.id == cache_id2)
                    space1 = cache1.capacity - sum(vid.size for vid in graph.videos if vid.id in perturbed_solution[cache_id1]) + video1_obj.size - video2_obj.size
                    space2 = cache2.capacity - sum(vid.size for vid in graph.videos if vid.id in perturbed_solution[cache_id2]) + video2_obj.size - video1_obj.size
                    if space1 >= 0 and space2 >= 0:
                        perturbed_solution[cache_id1].remove(video1)
                        perturbed_solution[cache_id1].append(video2)
                        perturbed_solution[cache_id2].remove(video2)
                        perturbed_solution[cache_id2].append(video1)
            elif operation == 1:  # Add
                cache_id = random.choice(cache_ids)
                cache = next(cache for cache in graph.caches if cache.id == cache_id)
                available_videos = [
                    video.id
                    for video in graph.videos
                    if video.id not in perturbed_solution[cache_id]
                    and cache.capacity >= sum(graph.videos[vid_id].size for vid_id in perturbed_solution[cache_id]) + video.size
                ]
                if available_videos:
                    video_to_add = random.choice(available_videos)
                    perturbed_solution[cache_id].append(video_to_add)
            elif operation == 2:  # Remove
                cache_id = random.choice(cache_ids)
                if perturbed_solution[cache_id]:
                    video_to_remove = random.choice(perturbed_solution[cache_id])
                    perturbed_solution[cache_id].remove(video_to_remove)
    return perturbed_solution
