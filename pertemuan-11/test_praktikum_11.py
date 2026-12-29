
import unittest

from praktikum_11 import GraphMatrix, GraphList


class TestGraphMatrix(unittest.TestCase):

    def test_adjacency_matrix_undirected(self):
        graph = GraphMatrix(4, directed=False)

        graph.add_edge(0, 1)
        graph.add_edge(0, 2)

        self.assertEqual(graph.matrix[0][1], 1)
        self.assertEqual(graph.matrix[1][0], 1)
        self.assertTrue(graph.is_adjacent(0, 2))
        self.assertFalse(graph.is_adjacent(1, 3))

        graph.remove_edge(0, 1)
        self.assertFalse(graph.is_adjacent(0, 1))


class TestGraphList(unittest.TestCase):

    def create_city_graph(self):
        graph = GraphList()

        edges = [
            ("Malang", "Surabaya"),
            ("Malang", "Blitar"),
            ("Surabaya", "Gresik"),
            ("Surabaya", "Mojokerto"),
            ("Blitar", "Kediri"),
            ("Mojokerto", "Kediri")
        ]

        for u, v in edges:
            graph.add_edge(u, v)

        return graph

    def test_graph_list_bfs_and_dfs(self):
        graph = self.create_city_graph()

        self.assertEqual(len(graph.bfs("Malang")), 6)
        self.assertEqual(len(graph.dfs("Malang")), 6)

    def test_cycle_detection_and_shortest_path(self):
        graph = self.create_city_graph()

        graph.add_edge("Kediri", "Malang")

        self.assertTrue(graph.has_cycle_undirected())

        path = graph.shortest_path_bfs("Malang", "Kediri")
        self.assertEqual(path, ["Malang", "Kediri"])

    def test_graph_without_cycle(self):
        graph = GraphList()
        graph.add_edge("A", "B")
        graph.add_edge("B", "C")

        self.assertFalse(graph.has_cycle_undirected())
        self.assertEqual(
            graph.shortest_path_bfs("A", "C"),
            ["A", "B", "C"]
        )


if __name__ == "__main__":
    unittest.main()
