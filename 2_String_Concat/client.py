'''Design a distributed application using RMI for remote computation where client submits two strings to 
the server and server returns the concatenation of the given strings.'''
import Pyro4

# Connect to remote server
server = Pyro4.Proxy("PYRONAME:string.server")

# Take input
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# Remote method call
result = server.concatenate(str1, str2)

# Display result
print("Concatenated String:", result)