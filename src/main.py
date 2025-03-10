from parser import *

if __name__ == '__main__':
    graph = read_dataset("data/me_at_the_zoo.in")

    graph.caches[3].videos.append(graph.videos[0])
    graph.caches[3].videos.append(graph.videos[1])
    graph.caches[3].videos.append(graph.videos[2])

    write_output("output.txt", graph.caches)