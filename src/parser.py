from classes import *

def read_dataset(path):
    with open(path, 'r') as f:
        # Dataset Parameters
        nVideos, nEndpoints, nRequests, nCaches, sCaches = [int(i) for i in f.readline().split(" ")]

        # Video Sizes
        sVideos = [int(i) for i in f.readline().split(" ")]

        # Endpoints
        endpoints = []
        for e in range(nEndpoints):
            LD, K = [int(i) for i in f.readline().split(" ")]

            # Connected Caches
            connections = []
            for c in range(K):
                cacheID, cacheLatency = [int(i) for i in f.readline().split(" ")]
                connections.append((cacheID, cacheLatency))

            endpoints.append(Endpoint(e, LD, connections))

        # Requests
        requests = []
        for r in range(nRequests):
            RV, RE, RN = [int(i) for i in f.readline().split(" ")]
            requests.append(Request(RV, RE, RN))

        return nVideos, nEndpoints, nRequests, nCaches, sCaches, sVideos, endpoints, requests
