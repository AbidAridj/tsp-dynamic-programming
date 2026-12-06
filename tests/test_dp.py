import unittest

from src.exact import solve_tsp
from src.dp import solve_tsp_dp


class TestDPTSP(unittest.TestCase):

    def setUp(self):
        self.distance_matrix = [
            [0, 10, 15, 20],
            [10, 0, 35, 25],
            [15, 35, 0, 30],
            [20, 25, 30, 0]
        ]

    def test_same_cost_as_exact(self):
        exact_cost, _ = solve_tsp(self.distance_matrix)
        dp_cost, _ = solve_tsp_dp(self.distance_matrix)
        self.assertEqual(exact_cost, dp_cost)

    def test_tour_starts_and_ends_at_zero(self):
        cost, tour = solve_tsp_dp(self.distance_matrix)
        self.assertEqual(tour[0], 0)
        self.assertEqual(tour[-1], 0)

    def test_every_city_visited_once(self):
        cost, tour = solve_tsp_dp(self.distance_matrix)
        self.assertEqual(sorted(tour[:-1]), [0, 1, 2, 3])

    def test_single_city(self):
        cost, tour = solve_tsp_dp([[0]])
        self.assertEqual(cost, 0)
        self.assertEqual(tour, [0, 0])

    def test_two_cities(self):
        matrix = [[0, 10], [10, 0]]
        cost, tour = solve_tsp_dp(matrix)
        self.assertEqual(cost, 20)
        self.assertEqual(tour, [0, 1, 0])


if __name__ == "__main__":
    unittest.main()