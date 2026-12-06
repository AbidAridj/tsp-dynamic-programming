# Traveling Salesman Problem (TSP) : Algorithm Comparison

## 1. Project Overview

This project focuses on solving the **Traveling Salesman Problem (TSP)** using different algorithmic approaches and comparing their performance.

Given a set of cities and the distances between them, the objective is to find the shortest possible tour that:

- Starts from a designated city.
- Visits every other city exactly once.
- Returns to the starting city.

The project explores the difference between an exhaustive search approach and a dynamic programming approach, with a focus on solution correctness and execution time.

## 2. Project Objectives

- Implement an exact solution using Brute Force.
- Implement an optimized solution using Dynamic Programming (Held-Karp).
- Compare the algorithms in terms of execution time and performance.
- Test the correctness of the solutions.
- Allow users to provide their own distance matrices.
- Visualize the graph and its optimal tour.
- Eventually provide an interface for manually creating and editing graphs.

## 3. Algorithms

### Brute Force — Exact Method

The algorithm explores all possible permutations of the cities (while fixing city 0 as the starting point) and calculates the total cost of each possible tour.

It returns the tour with the minimum cost.

- Time complexity: (O(n!))
- Guarantees an optimal solution.
- Becomes computationally expensive as the number of cities increases.

### Bellman-Held-Karp — Dynamic Programming

This approach uses dynamic programming and memoization to avoid repeatedly solving the same subproblems.

It finds an optimal solution while significantly reducing the computational complexity compared with Brute Force.

- Time complexity: (O(n^2 2^n))
- Guarantees an optimal solution.
- More efficient than Brute Force for larger instances.

## 4. Benchmarking and Performance Analysis

The project includes a benchmarking module designed to:

- Generate reproducible, symmetric distance matrices.
- Execute the algorithms on the same problem instances.
- Measure execution time using Python's high-resolution timer.
- Repeat executions to obtain more reliable measurements.
- Calculate average and minimum execution times.
- Export benchmark results to a CSV file.

The final comparison include both algorithms on common problem sizes.

## 5. Input and Graph Representation

The graph is represented using a **distance matrix**, where each element represents the distance between two cities.

The current implementation accepts a distance matrix directly as an argument, allowing users to define their own problem instances in Python.

Future development will allow users to:

- Enter the number of cities.
- Define distances between cities manually.
- Create a weighted graph from their input.
- Visualize the graph before solving it.

## 6. Visualization and Interface

A graph visualization component is used to display:

- Cities as nodes.
- Distances as weighted edges.
- The optimal tour highlighted on the graph.
- The total cost of the optimal route.

## 7. Project Structure

```text
tsp-dynamic-programming/
│
├── src/
│   ├── exact.py
│   ├── benchmark.py
│   ├── held_karp.py          
│   └── visualization.py      
│
├── tests/
│   ├── test_exact.py
│   ├── test_benchmark.py
│   └── test_held_karp.py     
│
├── results/
│   └── benchmark_results.csv
│
├── main.py                  
├── README.md
└── .gitignore
```

## 8. Technologies Used

- **Python** — Main programming language.
- **Git and GitHub** — Version control and team collaboration.
- **unittest** — Automated testing.
- **CSV** — Exporting benchmark results.
- **Matplotlib / NetworkX** — Potential tools for graph visualization.

## 9. Running the Project

Clone the repository:

```bash
git clone https://github.com/AbidAridj/tsp-dynamic-programming.git
cd tsp-dynamic-programming
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

The Brute Force algorithm and benchmarking modules can currently be imported and executed from Python.

Full project execution and integration of both algorithms will be available once the main module is completed.

## 10. Expected Outcome

The final project aims to provide a functional comparison between two exact TSP-solving approaches.

By combining algorithmic implementation, automated testing, benchmarking, and graph visualization, the project will demonstrate how different algorithmic strategies affect computational performance as the problem size increases.
