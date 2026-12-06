
import unittest

from src.exact import solve_tsp


class TestExactTSP(unittest.TestCase):

    def setUp(self):
        self.distance_matrix = [
            [0, 10, 15, 20],
            [10, 0, 35, 25],
            [15, 35, 0, 30],
            [20, 25, 30, 0]
        ]

    def test_minimum_cost(self):
        cost, tour = solve_tsp(self.distance_matrix)

        self.assertEqual(cost, 80)

    def test_tour_starts_and_ends_at_zero(self):
        cost, tour = solve_tsp(self.distance_matrix)

        self.assertEqual(tour[0], 0)
        self.assertEqual(tour[-1], 0)

    def test_every_city_is_visited_once(self):
        cost, tour = solve_tsp(self.distance_matrix)

        visited_cities = tour[:-1]

        self.assertEqual(sorted(visited_cities), [0, 1, 2, 3])

    def test_single_city(self):
        cost, tour = solve_tsp([[0]])

        self.assertEqual(cost, 0)
        self.assertEqual(tour, [0, 0])

    def test_two_cities(self):
        matrix = [
            [0, 10],
            [10, 0]
        ]

        cost, tour = solve_tsp(matrix)

        self.assertEqual(cost, 20)
        self.assertEqual(tour, [0, 1, 0])

    def test_empty_matrix(self):
        with self.assertRaises(ValueError):
            solve_tsp([])

    def test_non_square_matrix(self):
        matrix = [
            [0, 10],
            [10, 0, 20]
        ]

        with self.assertRaises(ValueError):
            solve_tsp(matrix)

    def test_negative_distance(self):
        matrix = [
            [0, -10],
            [-10, 0]
        ]

        with self.assertRaises(ValueError):
            solve_tsp(matrix)


if __name__ == "__main__":
    unittest.main()
