import os

from objects import *

def write_output(path, caches):
    if not os.path.exists("output"):
        os.makedirs("output")

    path = "output/" + path

    if os.path.exists(path):
        open(path, 'w').close()

    usedCaches = []
    for cache in caches:
        if len(cache.videos) > 0:
            usedCaches.append(cache.id)

    with open(path, 'w') as f:
        f.write(str(len(usedCaches)) + "\n")
        for cacheID in usedCaches:
            f.write(str(cacheID) + " " + " ".join([str(video.id) for video in caches[cacheID].videos]) + "\n")

def read_dataset(path):
    # Read the file and store the data
    with open(path, 'r') as f:
        # Dataset Parameters
        nVideos, nEndpoints, nRequests, nCaches, sCaches = [int(i) for i in f.readline().split(" ")]

        # Videos
        videos = [Video(i, int(s), [], []) for i, s in enumerate(f.readline().split(" "))]

        # Caches
        caches = [Cache(i, sCaches, [], []) for i in range(nCaches)]

        # Endpoints
        endpoints = []
        for e in range(nEndpoints):
            LD, K = [int(i) for i in f.readline().split(" ")]

            # Connected Caches
            connections = []
            for c in range(K):
                cacheID, cacheLatency = [int(i) for i in f.readline().split(" ")]
                connections.append((cacheID, cacheLatency))
                caches[cacheID].endpoints.append((e, cacheLatency))

            endpoints.append(Endpoint(e, LD, connections, []))

        # Requests
        requests = []
        for r in range(nRequests):
            RV, RE, RN = [int(i) for i in f.readline().split(" ")]
            videos[RV].requests.append(r)
            endpoints[RE].requests.append(r)
            requests.append(Request(r, RV, RE, RN))

    # Build the Graph with the stored data

    graph = Graph(
        # Dataset Parameters
        nVideos, nEndpoints, nRequests, nCaches, sCaches,
        # Dataset Objects
        videos, caches, requests, endpoints
    )

    return graph
