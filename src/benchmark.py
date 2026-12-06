
import csv
import random
import time
from statistics import mean


def generate_distance_matrix(n, seed=42, min_distance=1, max_distance=100):
    """
    Generate a reproducible symmetric distance matrix.

    The distance from city i to city j is the same as
    the distance from city j to city i.
    """

    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError("Number of cities must be a positive integer.")

    if min_distance < 0 or max_distance < min_distance:
        raise ValueError("Invalid distance range.")

    rng = random.Random(seed)

    matrix = [[0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(i + 1, n):
            distance = rng.randint(min_distance, max_distance)
            matrix[i][j] = distance
            matrix[j][i] = distance

    return matrix


def benchmark_algorithms(algorithms, city_counts, repeats=3, seed=42):
    """
    Measure the execution time of several TSP algorithms.

    Args:
        algorithms: Dictionary mapping algorithm names to functions.
                    Each function must accept a distance matrix and
                    return (best_cost, best_tour).
        city_counts: List of city counts to benchmark.
        repeats: Number of executions per algorithm and city count.
        seed: Seed used to generate reproducible matrices.

    Returns:
        A list of dictionaries containing benchmark results.
    """

    if not algorithms:
        raise ValueError("At least one algorithm is required.")

    if not isinstance(repeats, int) or isinstance(repeats, bool) or repeats < 1:
        raise ValueError("Repeats must be a positive integer.")

    results = []

    for n in city_counts:
        matrix = generate_distance_matrix(n, seed=seed + n)

        expected_cost = None

        for algorithm_name, algorithm in algorithms.items():
            execution_times = []
            best_cost = None

            for _ in range(repeats):
                start_time = time.perf_counter()

                cost, tour = algorithm(matrix)

                end_time = time.perf_counter()

                execution_times.append(end_time - start_time)
                best_cost = cost

                if expected_cost is None:
                    expected_cost = cost
                elif cost != expected_cost:
                    raise ValueError(
                        f"Different results for {algorithm_name} "
                        f"with {n} cities."
                    )

            results.append({
                "city_count": n,
                "algorithm": algorithm_name,
                "best_cost": best_cost,
                "average_time_seconds": mean(execution_times),
                "minimum_time_seconds": min(execution_times),
                "repeats": repeats
            })

    return results


def save_results_to_csv(results, filename="results/benchmark_results.csv"):
    """
    Save benchmark results to a CSV file.
    """

    if not results:
        raise ValueError("No benchmark results to save.")

    fieldnames = [
        "city_count",
        "algorithm",
        "best_cost",
        "average_time_seconds",
        "minimum_time_seconds",
        "repeats"
    ]

    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)
