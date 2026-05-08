from xmlrpc.server import SimpleXMLRPCServer

# Function to calculate factorial
def factorial(n):
    if n < 0:
        return "Factorial not possible for negative numbers"

    result = 1
    for i in range(1, n + 1):
        result = result * i

    return result

# Create server
server = SimpleXMLRPCServer(("localhost", 8000))

print("Server is running on port 8000...")

# Register function
server.register_function(factorial, "factorial")

# Start server
server.serve_forever()