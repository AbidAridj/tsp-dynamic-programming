import os

from src.exact import solve_tsp
from src.dp import solve_tsp_dp
from src.benchmark import benchmark_algorithms, save_results_to_csv

RESULTS_DIR = "results"
RESULTS_FILE = os.path.join(RESULTS_DIR, "benchmark_results.csv")

os.makedirs(RESULTS_DIR, exist_ok=True)

# Brute force explose vite : on la limite a des petits n.
algorithms_both = {
    "Brute Force": solve_tsp,
    "Held-Karp (DP)": solve_tsp_dp,
}

results = benchmark_algorithms(
    algorithms_both,
    city_counts=[4, 6, 8, 9],  # au-dela de 9-10, brute force devient trop lent
    repeats=3,
)

# DP seule : on peut monter plus haut (jusqu'a ~15-18 villes raisonnablement)
algorithms_dp_only = {"Held-Karp (DP)": solve_tsp_dp}
results += benchmark_algorithms(
    algorithms_dp_only,
    city_counts=[10, 12, 14],
    repeats=2,
)

save_results_to_csv(results, filename=RESULTS_FILE)

print(f"{'Villes':<8}{'Algorithme':<18}{'Cout':<10}{'Temps moyen (s)':<18}")
for r in results:
    print(f"{r['city_count']:<8}{r['algorithm']:<18}{r['best_cost']:<10}{r['average_time_seconds']:<18.6f}")

print(f"\nResultats sauvegardes dans {RESULTS_FILE}")