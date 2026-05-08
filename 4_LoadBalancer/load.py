'''Write code to simulate requests coming from clients and distribute them among the servers using the 
load balancing algorithms.'''
import random

class LoadBalancer:

    def __init__(self, servers):
        self.servers = servers
        self.index = 0

    # Round Robin Algorithm
    def round_robin(self):
        server = self.servers[self.index]
        self.index = (self.index + 1) % len(self.servers)
        return server

    # Random Load Balancing
    def random_selection(self):
        return random.choice(self.servers)


# List of servers
servers = ["Server 1", "Server 2", "Server 3"]

# Create object
lb = LoadBalancer(servers)

# Simulate client requests
num_requests = 10

for i in range(num_requests):

    print(f"\nRequest {i+1}")

    # Round Robin
    rr_server = lb.round_robin()
    print("Round Robin ->", rr_server)

    # Random Selection
    random_server = lb.random_selection()
    print("Random Selection ->", random_server)