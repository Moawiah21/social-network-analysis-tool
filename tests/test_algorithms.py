"""Regression tests for the graph algorithms and dataset helpers."""
import unittest

import networkx as nx

from betweenness_centrality import calculate_betweenness_centrality
from closeness_centrality import calculate_closeness_centrality
from community_detection import detect_communities_girvan_newman
from data_loader import load_connected_random_graph, load_karate_club
from degree_centrality import calculate_degree_centrality
from evaluation import measure_runtime
from pagerank import calculate_pagerank


class CentralityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.graphs = (
            nx.path_graph(6),
            nx.cycle_graph(8),
            load_karate_club(),
        )

    def assert_scores_close(self, observed, expected, tolerance):
        self.assertEqual(set(observed), set(expected))
        for node in expected:
            with self.subTest(node=node):
                self.assertAlmostEqual(observed[node], expected[node], delta=tolerance)

    def test_degree_matches_networkx(self):
        for graph in self.graphs:
            with self.subTest(nodes=graph.number_of_nodes(), edges=graph.number_of_edges()):
                self.assert_scores_close(
                    calculate_degree_centrality(graph), nx.degree_centrality(graph), 1e-10
                )

    def test_betweenness_matches_networkx(self):
        for graph in self.graphs:
            with self.subTest(nodes=graph.number_of_nodes(), edges=graph.number_of_edges()):
                self.assert_scores_close(
                    calculate_betweenness_centrality(graph),
                    nx.betweenness_centrality(graph),
                    1e-9,
                )

    def test_closeness_matches_networkx(self):
        for graph in self.graphs:
            with self.subTest(nodes=graph.number_of_nodes(), edges=graph.number_of_edges()):
                self.assert_scores_close(
                    calculate_closeness_centrality(graph),
                    nx.closeness_centrality(graph),
                    1e-9,
                )

    def test_pagerank_matches_networkx_on_connected_graphs(self):
        for graph in self.graphs:
            with self.subTest(nodes=graph.number_of_nodes(), edges=graph.number_of_edges()):
                self.assert_scores_close(
                    calculate_pagerank(graph), nx.pagerank(graph, weight=None), 2e-4
                )

    def test_connected_random_graph_loader(self):
        graph = load_connected_random_graph(num_nodes=30, probability=0.12, seed=42)
        self.assertEqual(graph.number_of_nodes(), 30)
        self.assertTrue(nx.is_connected(graph))

    def test_community_detection_partition(self):
        graph = load_karate_club()
        communities = detect_communities_girvan_newman(graph, level=2)
        self.assertEqual(len(communities), 2)
        flattened = [node for community in communities for node in community]
        self.assertEqual(set(flattened), set(graph.nodes()))
        self.assertEqual(len(flattened), graph.number_of_nodes())

    def test_runtime_helper(self):
        result, runtime = measure_runtime(sum, [1, 2, 3])
        self.assertEqual(result, 6)
        self.assertGreaterEqual(runtime, 0)


if __name__ == "__main__":
    unittest.main()
