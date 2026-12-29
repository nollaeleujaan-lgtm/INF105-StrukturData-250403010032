
from custom_queue import LinkedQueue


class GraphMatrix:
    """Representasi graf menggunakan Adjacency Matrix."""

    def __init__(self, num_vertices, directed=False):
        self.num_vertices = num_vertices
        self.directed = directed
        self.matrix = [
            [0 for _ in range(num_vertices)]
            for _ in range(num_vertices)
        ]

    def _validate_vertex(self, vertex):
        if (
            not isinstance(vertex, int)
            or isinstance(vertex, bool)
            or not 0 <= vertex < self.num_vertices
        ):
            raise IndexError(
                f"Indeks simpul {vertex} di luar jangkauan!"
            )

    def add_edge(self, u, v, weight=1):
        """Menambahkan sisi antara dua simpul."""
        self._validate_vertex(u)
        self._validate_vertex(v)

        self.matrix[u][v] = weight

        if not self.directed:
            self.matrix[v][u] = weight

    def remove_edge(self, u, v):
        """Menghapus sisi antara dua simpul."""
        self._validate_vertex(u)
        self._validate_vertex(v)

        self.matrix[u][v] = 0

        if not self.directed:
            self.matrix[v][u] = 0

    def is_adjacent(self, u, v):
        """Memeriksa hubungan langsung dua simpul."""
        self._validate_vertex(u)
        self._validate_vertex(v)

        return self.matrix[u][v] != 0

    def display(self):
        """Menampilkan matriks ketetanggaan."""
        for row in self.matrix:
            print(" ".join(f"{value:2d}" for value in row))


class GraphList:
    """Representasi graf menggunakan Adjacency List."""

    def __init__(self, directed=False):
        self.adj_list = {}
        self.directed = directed

    def add_vertex(self, vertex):
        """Menambahkan simpul baru."""
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []

    def add_edge(self, u, v):
        """Menambahkan sisi antara dua simpul."""
        self.add_vertex(u)
        self.add_vertex(v)

        if v not in self.adj_list[u]:
            self.adj_list[u].append(v)

        if not self.directed and u not in self.adj_list[v]:
            self.adj_list[v].append(u)

    def bfs(self, start_vertex):
        """Breadth-First Search menggunakan LinkedQueue."""
        if start_vertex not in self.adj_list:
            raise ValueError(
                f"Simpul awal '{start_vertex}' tidak ditemukan!"
            )

        visited = set()
        queue = LinkedQueue()
        result = []

        visited.add(start_vertex)
        queue.enqueue(start_vertex)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current)

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue(neighbor)

        return result

    def dfs(self, start_vertex):
        """Depth-First Search menggunakan rekursi."""
        if start_vertex not in self.adj_list:
            raise ValueError(
                f"Simpul awal '{start_vertex}' tidak ditemukan!"
            )

        visited = set()
        result = []

        self._dfs_recursive(start_vertex, visited, result)

        return result

    def _dfs_recursive(self, current, visited, result):
        visited.add(current)
        result.append(current)

        for neighbor in self.adj_list[current]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, result)

    def has_cycle_undirected(self):
        """Mendeteksi siklus pada graf tidak berarah."""
        if self.directed:
            raise ValueError(
                "Metode ini hanya untuk graf tidak berarah!"
            )

        visited = set()

        def dfs_cycle(current, parent):
            visited.add(current)

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    if dfs_cycle(neighbor, current):
                        return True
                elif neighbor != parent:
                    return True

            return False

        for vertex in self.adj_list:
            if vertex not in visited:
                if dfs_cycle(vertex, None):
                    return True

        return False

    def shortest_path_bfs(self, start, goal):
        """Mencari jalur dengan jumlah sisi paling sedikit."""
        if start not in self.adj_list:
            raise ValueError(
                f"Simpul awal '{start}' tidak ditemukan!"
            )

        if goal not in self.adj_list:
            raise ValueError(
                f"Simpul tujuan '{goal}' tidak ditemukan!"
            )

        queue = LinkedQueue()
        visited = {start}

        queue.enqueue([start])

        while not queue.is_empty():
            path = queue.dequeue()
            current = path[-1]

            if current == goal:
                return path

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    new_path = path + [neighbor]
                    queue.enqueue(new_path)

        return None


if __name__ == "__main__":
    print("=== GRAPH MATRIX ===")

    graph_matrix = GraphMatrix(5)

    edges = [
        (0, 1),
        (0, 2),
        (1, 3),
        (2, 3),
        (3, 4)
    ]

    for u, v in edges:
        graph_matrix.add_edge(u, v)

    graph_matrix.display()

    print("\n=== GRAPH LIST ===")

    graph = GraphList(directed=False)

    city_edges = [
        ("Malang", "Surabaya"),
        ("Malang", "Blitar"),
        ("Surabaya", "Gresik"),
        ("Surabaya", "Mojokerto"),
        ("Blitar", "Kediri"),
        ("Mojokerto", "Kediri")
    ]

    for u, v in city_edges:
        graph.add_edge(u, v)

    print("BFS:", graph.bfs("Malang"))
    print("DFS:", graph.dfs("Malang"))

    print("\n=== CYCLE DETECTION ===")

    graph.add_edge("Kediri", "Malang")

    print(
        "Apakah terdapat siklus?",
        graph.has_cycle_undirected()
    )

    print("\n=== SHORTEST PATH ===")

    print(
        "Jalur terpendek Malang ke Kediri:",
        graph.shortest_path_bfs("Malang", "Kediri")
    )
