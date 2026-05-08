'''Implement DEAP (Distributed Evolutionary Algorithms) using Python'''
import random
from deap import base, creator, tools, algorithms

# Create Fitness Function
creator.create("FitnessMax", base.Fitness, weights=(1.0,))

# Create Individual
creator.create("Individual", list, fitness=creator.FitnessMax)

toolbox = base.Toolbox()

# Generate random integer
toolbox.register("attr_int", random.randint, 1, 10)

# Create individual
toolbox.register("individual", tools.initRepeat,
                 creator.Individual,
                 toolbox.attr_int,
                 n=5)

# Create population
toolbox.register("population", tools.initRepeat,
                 list,
                 toolbox.individual)

# Fitness Function
def eval_function(individual):
    return (sum(individual),)

toolbox.register("evaluate", eval_function)

# Genetic Operators
toolbox.register("mate", tools.cxTwoPoint)
toolbox.register("mutate", tools.mutFlipBit, indpb=0.2)
toolbox.register("select", tools.selTournament, tournsize=3)

# Create Population
population = toolbox.population(n=4)

# Run Algorithm
result, log = algorithms.eaSimple(population,
                                  toolbox,
                                  cxpb=0.5,
                                  mutpb=0.2,
                                  ngen=5,
                                  verbose=True)

# Best Individual
best = tools.selBest(result, 1)[0]

print("\nBest Individual:", best)
print("Fitness:", best.fitness.values[0])