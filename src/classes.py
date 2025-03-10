class Endpoint:
    def __init__(self, ID, latency, connections):
        self.ID = ID
        self.latency = latency
        self.connections = connections

class Request:
    def __init__(self, video, endpoint, amount):
        self.video = video
        self.endpoint = endpoint
        self.amount = amount

class Graph:
    def __init__(self, nVideos, nEndpoints, nRequests, nCaches, sCaches, sVideos, endpoints, requests):
        self.nVideos = nVideos
        self.nEndpoints = nEndpoints
        self.nRequests = nRequests
        self.nCaches = nCaches
        self.sCaches = sCaches
        self.sVideos = sVideos
        self.endpoints = endpoints
        self.requests = requests
