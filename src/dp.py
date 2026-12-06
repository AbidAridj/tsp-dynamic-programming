from itertools import combinations

from src.exact import _validate_distance_matrix


def solve_tsp_dp(distance_matrix):
    """
    Resout le PVC avec l'algorithme de Held-Karp (programmation dynamique).
    Complexite : O(n^2 * 2^n) en temps, O(n * 2^n) en memoire.
    """

    n = _validate_distance_matrix(distance_matrix)

    if n == 1:
        return 0, [0, 0]

    
    C = {(1, 0): 0}
    parent = {}

    for subset_size in range(2, n + 1):
        
        for comb in combinations(range(1, n), subset_size - 1):
            mask = 1
            for c in comb:
                mask |= (1 << c)

            for j in comb:
                prev_mask = mask & ~(1 << j)
                candidates = [0] + [c for c in comb if c != j]

                best_cost = float("inf")
                best_i = -1

                for i in candidates:
                    if (prev_mask, i) not in C:
                        continue
                    cost = C[(prev_mask, i)] + distance_matrix[i][j]
                    if cost < best_cost:
                        best_cost = cost
                        best_i = i

                C[(mask, j)] = best_cost
                parent[(mask, j)] = best_i

    full_mask = (1 << n) - 1
    best_cost = float("inf")
    best_last = -1

    for j in range(1, n):
        if (full_mask, j) in C:
            cost = C[(full_mask, j)] + distance_matrix[j][0]
            if cost < best_cost:
                best_cost = cost
                best_last = j

    tour = []
    mask = full_mask
    j = best_last

    while j != 0:
        tour.append(j)
        prev_j = parent[(mask, j)]
        mask = mask & ~(1 << j)
        j = prev_j

    tour.append(0)
    tour.reverse()
    tour.append(0)

    return best_cost, tour