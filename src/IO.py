import os

from classes import *

def write_output(path, solution):
    if not os.path.exists("../output"):
        os.makedirs("../output")

    path = "../output/" + path

    if os.path.exists(path):
        open(path, 'w').close()

    with open(path, 'w') as f:
        f.write(str(sum(1 for videos in solution.values() if len(videos) > 0)) + "\n")
        for cacheID, videos in solution.items():
            f.write(str(cacheID) + " " + " ".join([str(video) for video in videos]) + "\n")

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

    return DataTable(
        # Dataset Parameters
        nVideos, nEndpoints, nRequests, nCaches, sCaches,
        # Dataset Objects
        videos, caches, requests, endpoints
    )
