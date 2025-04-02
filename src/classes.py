class Video: # Represents a video in the dataset
    def __init__(self, ID, size, caches, requests):
        self.id = ID # The Video ID for reference
        self.size = size # The size of the video in MB
        self.caches = caches # The list of cache servers that have this video
        self.requests = requests # The list of Request objects for this video

class Cache: # Represents a cache server in the dataset
    def __init__(self, ID, capacity, endpoints, videos):
        self.id = ID # The Cache ID for reference
        self.capacity = capacity # The capacity of the cache in MB
        self.endpoints = endpoints # A list of tuples containing the endpoint ID and the latency to that endpoint
        self.videos = videos # The list of videos that are stored in this cache

class Endpoint: # Represents an endpoint in the dataset
    def __init__(self, ID, latency, connections, requests):
        self.ID = ID # The Endpoint ID for reference
        self.latency = latency # The latency to the data center
        self.connections = connections # A list of tuples containing the cache ID and the latency to that cache
        self.requests = requests # A list of Request objects for this endpoint

class Request: # Represents a request in the dataset
    def __init__(self, ID, video, endpoint, amount):
        self.id = ID # The request ID for reference
        self.video = video # The video ID for reference
        self.endpoint = endpoint # The endpoint ID for reference
        self.amount = amount # The amount of requests for this video from this endpoint

class DataTable: # Represents the dataset
    def __init__(self, nVideos, nEndpoints, nRequests, nCaches, sCaches, videos, caches, requests, endpoints):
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
