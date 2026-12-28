import unittest
import example


class Connectivity(unittest.TestCase):
    def test_fixed_counts(self):
        nodes, edges = example.load()
        self.assertEqual(example.summarize(nodes, edges, 60), (60, 8, 8, 2, 7, 1))
        self.assertEqual(example.summarize(nodes, edges, 70), (70, 8, 7, 3, 4, 1))
        self.assertEqual(example.summarize(nodes, edges, 80), (80, 8, 6, 4, 3, 2))

    def test_boundary_includes_ties(self):
        nodes, edges = example.load()
        self.assertEqual(example.summarize(nodes, edges, 65)[2], 8)
        self.assertEqual(example.summarize(nodes, edges, 66)[2], 7)
        self.assertEqual(example.summarize(nodes, edges, 100)[3:], (8, 1, 8))
