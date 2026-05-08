'''Design a distributed application using RPC for remote computation where client submits an integer 
value to the server and server calculates factorial and returns the result to the client program. '''
import xmlrpc.client

# Connect to server
client = xmlrpc.client.ServerProxy("http://localhost:8000/")

# Take input from user
num = int(input("Enter a number: "))

# Call remote function
result = client.factorial(num)

# Display result
print("Factorial is:", result)