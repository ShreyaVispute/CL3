'''Implement Ant colony optimization by solving the Traveling salesman problem using 
python Problem statement- A salesman needs to visit a set of cities exactly once and 
return to the original city. The task is to find the shortest possible route that the salesman 
can take to visit all the cities and return to the starting city. '''
import random

# Distance matrix between cities
distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

num_cities = len(distance)

best_path = []
best_distance = 999999

# Simulate ants
for ant in range(5):

    cities = list(range(num_cities))

    # Start from city 0
    path = [0]

    cities.remove(0)

    current_city = 0

    total_distance = 0

    # Visit all cities
    while cities:

        next_city = random.choice(cities)

        total_distance += distance[current_city][next_city]

        path.append(next_city)

        current_city = next_city

        cities.remove(next_city)

    # Return to starting city
    total_distance += distance[current_city][0]

    path.append(0)

    print(f"\nAnt {ant+1}")
    print("Path:", path)
    print("Distance:", total_distance)

    # Update best path
    if total_distance < best_distance:

        best_distance = total_distance
        best_path = path

# Final Result
print("\nBest Path:", best_path)
print("Shortest Distance:", best_distance)