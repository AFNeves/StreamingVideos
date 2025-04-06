import os

try:
    from classes import *
except ModuleNotFoundError:
    from .classes import *

def write_output(filename, solution):
    """
    Write the output to a file in the specified path, following the specified format.

    Args:
        filename: The name of the output file.
        solution: The solution to be written to the file.

    Returns:
        None
    """

    # Check if the output directory exists, if not create it
    if not os.path.exists("../output"):
        os.makedirs("../output")

    # Update the path to include the output directory
    path = "../output/" + filename

    # Check if the file exists, if not create it
    if os.path.exists(path):
        open(path, 'w').close()

    # Write the solution to the file
    with open(path, 'w') as f:
        f.write(str(sum(1 for videos in solution.values() if len(videos) > 0)) + "\n")
        for cacheID, videos in solution.items():
            f.write(str(cacheID) + " " + " ".join([str(video) for video in videos]) + "\n")

def read_dataset(path):
    """
    Reads and parses the dataset from the specified path.

    Args:
        path: The path to the dataset.

    Returns:
        A DataTable object containing all the parsed data.
    """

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
