class Video:
    def __init__(self, ID, size, caches, requests):
        self.id = ID
        self.size = size
        self.caches = caches
        self.requests = requests

class Cache:
    def __init__(self, ID, capacity, endpoints, videos):
        self.id = ID
        self.capacity = capacity
        self.endpoints = endpoints
        self.videos = videos

class Endpoint:
    def __init__(self, ID, latency, connections, requests):
        self.ID = ID # The Endpoint ID for reference
        self.latency = latency # The latency to the data center
        self.connections = connections # A list of tuples containing the cache ID and the latency to that cache
        self.requests = requests # A list of Request objects for this endpoint

class Request:
    def __init__(self, video, endpoint, amount):
        self.video = video # The video ID for reference
        self.endpoint = endpoint # The endpoint ID for reference
        self.amount = amount # The amount of requests for this video from this endpoint

class Graph:
    def __init__(self, nVideos, nEndpoints, nRequests, nCaches, sCaches, videos, caches, endpoints, requests):
        # The following are the parameters of the dataset
        self.nVideos = nVideos # Number of videos in the dataset
        self.nEndpoints = nEndpoints # Number of endpoints in the dataset
        self.nRequests = nRequests # Number of requests in the dataset
        self.nCaches = nCaches # Number of caches in the dataset
        self.sCaches = sCaches # Size of the caches in the dataset in MB
        # The following are lists of objects
        self.videos = videos  # List of Video objects
        self.caches = caches # List of Cache objects
        self.requests = requests  # List of Request objects
        self.endpoints = endpoints # List of Endpoint objects
