
from custom_queue import LinkedQueue


class TreeNode:
    """Representasi simpul Binary Tree."""

    def __init__(self, data, size_kb=0):
        self.data = data
        self.size_kb = size_kb
        self.left = None
        self.right = None


class BinaryTree:
    """Implementasi Binary Tree Kustom."""

    def __init__(self, root_data=None):
        if isinstance(root_data, TreeNode):
            self.root = root_data
        elif root_data is not None:
            self.root = TreeNode(root_data)
        else:
            self.root = None

    # ==================================
    # TUGAS 1: PROPERTI STRUKTURAL TREE
    # ==================================

    def get_height(self, node):
        if node is None:
            return -1

        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    def count_nodes(self, node):
        if node is None:
            return 0

        return (
            1
            + self.count_nodes(node.left)
            + self.count_nodes(node.right)
        )

    def count_leaves(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (
            self.count_leaves(node.left)
            + self.count_leaves(node.right)
        )

    # ==================================
    # TUGAS 2: DFS TRAVERSAL
    # ==================================

    def preorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)

        return result

    def inorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)

        return result

    def postorder_traversal(self, node, result=None):
        if result is None:
            result = []

        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)

        return result

    # ==================================
    # TUGAS 3: BFS TRAVERSAL
    # ==================================

    def level_order_traversal(self):
        if self.root is None:
            return []

        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)

            if current.right is not None:
                queue.enqueue(current.right)

        return result


# ==================================
# TUGAS 2: KALKULASI UKURAN DIREKTORI
# ==================================

def calculate_total_size(node):
    if node is None:
        return 0

    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)

    return node.size_kb + left_size + right_size


# ==================================
# TUGAS 3: TREE RECONSTRUCTION
# ==================================

def build_tree_from_traversal(preorder_list, inorder_list):
    if not preorder_list and not inorder_list:
        return None

    if len(preorder_list) != len(inorder_list):
        raise ValueError("Jumlah data traversal tidak sama.")

    if len(set(preorder_list)) != len(preorder_list):
        raise ValueError("Data node harus unik.")

    if set(preorder_list) != set(inorder_list):
        raise ValueError("Data Pre-Order dan In-Order tidak cocok.")

    if not preorder_list:
        return None

    root_data = preorder_list[0]
    root = TreeNode(root_data)

    root_index = inorder_list.index(root_data)

    left_inorder = inorder_list[:root_index]
    right_inorder = inorder_list[root_index + 1:]

    left_preorder = preorder_list[1:1 + len(left_inorder)]
    right_preorder = preorder_list[1 + len(left_inorder):]

    root.left = build_tree_from_traversal(
        left_preorder, left_inorder
    )

    root.right = build_tree_from_traversal(
        right_preorder, right_inorder
    )

    return root


# ==================================
# PROGRAM UTAMA
# ==================================

if __name__ == "__main__":

    # Membuat Binary Tree
    tree = BinaryTree("A")

    tree.root.left = TreeNode("B")
    tree.root.right = TreeNode("C")

    tree.root.left.left = TreeNode("D")
    tree.root.left.right = TreeNode("E")

    tree.root.right.right = TreeNode("F")

    print("=== STRUKTUR BINARY TREE ===")
    print("        A")
    print("       / \\")
    print("      B   C")
    print("     / \\   \\")
    print("    D   E   F")

    # TUGAS 1
    print("\n=== PROPERTI STRUKTURAL ===")
    print("Tinggi Pohon:", tree.get_height(tree.root))
    print("Jumlah Node:", tree.count_nodes(tree.root))
    print("Jumlah Leaf:", tree.count_leaves(tree.root))

    # TUGAS 2
    print("\n=== DFS TRAVERSAL ===")
    print("Pre-Order:", tree.preorder_traversal(tree.root))
    print("In-Order:", tree.inorder_traversal(tree.root))
    print("Post-Order:", tree.postorder_traversal(tree.root))

    # KALKULASI UKURAN DIREKTORI
    root = TreeNode("Root")
    dokumen = TreeNode("Dokumen")
    media = TreeNode("Media")

    root.left = dokumen
    root.right = media

    dokumen.left = TreeNode("Skripsi.pdf", 2400)
    dokumen.right = TreeNode("Laporan.docx", 600)

    media.right = TreeNode("Video_Demo.mp4", 15000)

    print("\n=== KALKULASI UKURAN DIREKTORI ===")
    print(
        "Total ukuran direktori Root:",
        calculate_total_size(root),
        "KB"
    )

    # TUGAS 3: BFS
    print("\n=== BFS TRAVERSAL ===")
    print("Level-Order:", tree.level_order_traversal())

    # TUGAS 3: REKONSTRUKSI
    print("\n=== TREE RECONSTRUCTION ===")

    preorder_data = ['A', 'B', 'D', 'E', 'C', 'F']
    inorder_data = ['D', 'B', 'E', 'A', 'C', 'F']

    reconstructed_root = build_tree_from_traversal(
        preorder_data, inorder_data
    )

    reconstructed_tree = BinaryTree(reconstructed_root)

    print("Pre-Order:", preorder_data)
    print("In-Order:", inorder_data)
    print(
        "Post-Order hasil rekonstruksi:",
        reconstructed_tree.postorder_traversal(
            reconstructed_tree.root
        )
    )
