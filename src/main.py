from parser import *
from annealing import *

if __name__ == '__main__':
    graph = read_dataset("data/me_at_the_zoo.in")

    for caches in graph.caches:
        caches.videos.append(graph.videos[0])
        caches.videos.append(graph.videos[1])

    write_output("output.txt", graph.caches)

    new_graph = generateNeighbours(graph)

    for cache in graph.caches:
        for video in cache.videos:
            print(video.id)
        print("----")
    print("------------------------")
    for cache in new_graph.caches:
        for video in cache.videos:
            print(video.id)
        print("----")