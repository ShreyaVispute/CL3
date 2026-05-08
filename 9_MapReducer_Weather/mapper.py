'''PROBLEM STATEMENT: - 
Design and develop a distributed application to find the coolest/hottest year from the 
available weather data. Use weather data from the Internet and process it using Map Reduce. '''
import sys

# Read input data
for line in sys.stdin:

    # Remove spaces
    line = line.strip()

    # Split data
    data = line.split(",")

    # Example format:
    # Year,Temperature

    year = data[0]
    temp = float(data[1])

    # Emit year and temperature
    print(f"{year}\t{temp}")