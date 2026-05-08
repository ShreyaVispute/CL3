import Pyro4

@Pyro4.expose
class StringServer:

    def concatenate(self, str1, str2):
        return str1 + str2


# Create server object
daemon = Pyro4.Daemon()

# Locate name server
ns = Pyro4.locateNS()

# Register object
uri = daemon.register(StringServer)

# Register name with name server
ns.register("string.server", uri)

print("Server is running...")
print("URI:", uri)

# Wait for requests
daemon.requestLoop()