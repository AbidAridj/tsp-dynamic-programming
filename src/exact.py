
from itertools import permutations
from math import isfinite
from numbers import Real


def _validate_distance_matrix(distance_matrix):
    """
    Validate the distance matrix before running the algorithm.
    """

    if not isinstance(distance_matrix, (list, tuple)):
        raise TypeError("Distance matrix must be a list or tuple.")

    n = len(distance_matrix)

    if n == 0:
        raise ValueError("Distance matrix cannot be empty.")

    for row in distance_matrix:
        if not isinstance(row, (list, tuple)):
            raise TypeError("Each row must be a list or tuple.")

        if len(row) != n:
            raise ValueError("Distance matrix must be square.")

        for distance in row:
            if isinstance(distance, bool) or not isinstance(distance, Real):
                raise TypeError("Distances must be numeric.")

            if not isfinite(distance):
                raise ValueError("Distances must be finite.")

            if distance < 0:
                raise ValueError("Distances cannot be negative.")

    for i in range(n):
        if distance_matrix[i][i] != 0:
            raise ValueError("Diagonal elements must be zero.")

    return n


def solve_tsp(distance_matrix):
    """
    Solve the Traveling Salesman Problem using Brute Force.

    The tour starts and ends at city 0.

    Args:
        distance_matrix: A square matrix containing distances
                          between every pair of cities.

    Returns:
        A tuple (best_cost, best_tour):
            best_cost: Minimum total tour distance.
            best_tour: List of visited city indices,
                       starting and ending at city 0.
    """

    n = _validate_distance_matrix(distance_matrix)

    best_cost = float("inf")
    best_tour = None

    # Fix city 0 as the starting city.
    # Generate every possible ordering of the remaining cities.
    for ordering in permutations(range(1, n)):

        # Construct a complete tour.
        tour = (0,) + ordering + (0,)

        # Calculate the total distance of this tour.
        current_cost = sum(
            distance_matrix[tour[i]][tour[i + 1]]
            for i in range(n)
        )

        # Keep the best tour found so far.
        if current_cost < best_cost:
            best_cost = current_cost
            best_tour = list(tour)

    return best_cost, best_tour
