# Computer Laboratory III – AI & DS Practicals

This repository contains all practical assignments for **Computer Laboratory III** of Artificial Intelligence & Data Science.

---

# Requirements

## Software Required

- Python 3.10+
- Java JDK 8 or above
- VS Code / PyCharm / IntelliJ / BlueJ
- Hadoop (for MapReduce practical)
- Git

---

# Python Libraries Installation

Install required Python libraries:

```bash
pip install Pyro4
pip install deap
```

---

# Assignment 1 – RPC Factorial Program

## Files

- `server.py`
- `client.py`

## Run Server

```bash
python server.py
```

## Run Client

Open another terminal:

```bash
python client.py
```

---

# Assignment 2 – RMI String Concatenation using Pyro4

## Files

- `server.py`
- `client.py`

## Start Pyro Name Server

```bash
pyro4-ns
```

## Run Server

```bash
python server.py
```

## Run Client

Open another terminal:

```bash
python client.py
```

---

# Assignment 3 – Fuzzy Set Operations

## File

- `fuzzy.py`

## Run

```bash
python fuzzy.py
```

---

# Assignment 4 – Load Balancing Algorithms

## File

- `load_balancer.py`

## Run

```bash
python load_balancer.py
```

---

# Assignment 5 – Genetic Algorithm

## File

- `genetic_algorithm.py`

## Run

```bash
python genetic_algorithm.py
```

---

# Assignment 6 – Clonal Selection Algorithm

## File

- `clonal_selection.py`

## Run

```bash
python clonal_selection.py
```

---

# Assignment 7 – DEAP (Distributed Evolutionary Algorithms)

## Install DEAP

```bash
pip install deap
```

## File

- `practical7.py`

> NOTE:
> Do NOT name your file `deap.py`
> because it conflicts with the DEAP library.

## Run

```bash
python practical7.py
```

---

# Assignment 8 – Distributed Hotel Booking System using Java RMI

## Files

- `HotelService.java`
- `HotelServer.java`
- `HotelClient.java`

## Compile Java Files

```bash
javac *.java
```

## Run Server

```bash
java HotelServer
```

## Run Client

Open another terminal:

```bash
java HotelClient
```

---

# Assignment 9 – MapReduce Weather Analysis

## Files

- `mapper.py`
- `reducer.py`
- `weather.txt`

## Run

### Linux / macOS

```bash
cat weather.txt | python mapper.py | sort | python reducer.py
```

### Windows PowerShell

```powershell
Get-Content weather.txt | python mapper.py | sort | python reducer.py
```

---

# Assignment 10 – Ant Colony Optimization (ACO)

## File

- `aco_tsp.py`

## Run

```bash
python aco_tsp.py
```

---

# GitHub Commands

## Initialize Repository

```bash
git init
```

## Add Files

```bash
git add .
```

## Commit Changes

```bash
git commit -m "Added Computer Laboratory III Practicals"
```

## Add Remote Repository

```bash
git remote add origin <repository_url>
```

## Push Code

```bash
git push -u origin main
```

---

# Topics Covered

- Remote Procedure Call (RPC)
- Remote Method Invocation (RMI)
- Fuzzy Logic
- Load Balancing
- Genetic Algorithms
- Clonal Selection Algorithm
- DEAP
- Java RMI
- MapReduce
- Ant Colony Optimization

---

# Author

**Mangesh Pawar**  
Artificial Intelligence & Data Science
