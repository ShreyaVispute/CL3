'''Implementation of Clonal selection algorithm using Python.'''
import random

# Fitness Function
# Goal: maximize x^2
def fitness(x):
    return x * x

# Initial population (antibodies)
population = [random.randint(1, 10) for _ in range(5)]

generations = 5

for g in range(generations):

    print(f"\nGeneration {g+1}")
    print("Population:", population)

    # Calculate fitness
    fitness_values = []

    for item in population:
        fitness_values.append(fitness(item))

    print("Fitness:", fitness_values)

    # Select best antibodies
    sorted_population = sorted(population, key=fitness, reverse=True)

    best = sorted_population[:2]

    print("Selected Best:", best)

    # Cloning
    clones = []

    for antibody in best:
        clones.append(antibody)
        clones.append(antibody)

    print("Clones:", clones)

    # Mutation
    mutated = []

    for clone in clones:
        mutation = clone + random.randint(-1, 1)

        # Keep value positive
        if mutation < 1:
            mutation = 1

        mutated.append(mutation)

    print("Mutated Clones:", mutated)

    # New population
    population = mutated + [random.randint(1, 10)]

# Final Best Solution
best_solution = max(population, key=fitness)

print("\nBest Solution:", best_solution)
print("Best Fitness:", fitness(best_solution))