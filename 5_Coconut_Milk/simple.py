import random

# Fitness Function
# Goal: Find maximum value of x^2
def fitness(x):
    return x * x

# Generate initial population
population = [random.randint(1, 10) for _ in range(6)]

generations = 5

for g in range(generations):

    print(f"\nGeneration {g+1}")
    print("Population:", population)

    # Calculate fitness
    fitness_values = []

    for individual in population:
        fitness_values.append(fitness(individual))

    print("Fitness:", fitness_values)

    # Selection (Top 2 individuals)
    sorted_population = sorted(population, key=fitness, reverse=True)

    parent1 = sorted_population[0]
    parent2 = sorted_population[1]

    print("Selected Parents:", parent1, parent2)

    # Crossover
    child1 = (parent1 + parent2) // 2
    child2 = child1 + random.randint(-1, 1)

    # Mutation
    child2 = child2 + random.randint(-1, 1)

    # New Population
    population = [parent1, parent2, child1, child2,
                  random.randint(1, 10),
                  random.randint(1, 10)]

# Best Solution
best = max(population, key=fitness)

print("\nBest Solution:", best)
print("Best Fitness:", fitness(best))