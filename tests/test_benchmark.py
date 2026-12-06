
import unittest
import os
import tempfile

from src.exact import solve_tsp
from src.benchmark import (
    generate_distance_matrix,
    benchmark_algorithms,
    save_results_to_csv
)


class TestBenchmark(unittest.TestCase):

    def test_generated_matrix_is_symmetric(self):
        matrix = generate_distance_matrix(5, seed=42)

        for i in range(5):
            for j in range(5):
                self.assertEqual(matrix[i][j], matrix[j][i])

    def test_same_seed_generates_same_matrix(self):
        matrix1 = generate_distance_matrix(5, seed=42)
        matrix2 = generate_distance_matrix(5, seed=42)

        self.assertEqual(matrix1, matrix2)

    def test_benchmark_exact_algorithm(self):
        algorithms = {
            "Brute Force": solve_tsp
        }

        results = benchmark_algorithms(
            algorithms,
            city_counts=[4, 5],
            repeats=2
        )

        self.assertEqual(len(results), 2)

        for result in results:
            self.assertGreater(result["average_time_seconds"], 0)
            self.assertEqual(result["repeats"], 2)

    def test_save_results_to_csv(self):
        results = benchmark_algorithms(
            {"Brute Force": solve_tsp},
            city_counts=[4],
            repeats=1
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            filename = os.path.join(temp_dir, "results.csv")

            save_results_to_csv(results, filename)

            self.assertTrue(os.path.exists(filename))


if __name__ == "__main__":
    unittest.main()
