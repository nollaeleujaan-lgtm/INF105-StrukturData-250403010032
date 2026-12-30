
class MinHeap:
    """Implementasi Min-Heap Kustom berbasis Array 1D."""

    def __init__(self):
        self._heap = []

    def __len__(self):
        return len(self._heap)

    def is_empty(self):
        return len(self._heap) == 0

    def _parent(self, i):
        return (i - 1) // 2

    def _left(self, i):
        return 2 * i + 1

    def _right(self, i):
        return 2 * i + 2

    def peek(self):
        """Mengintip elemen terkecil tanpa menghapusnya."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")
        return self._heap[0]

    def insert(self, value):
        """Menyisipkan elemen baru ke dalam Min-Heap."""
        self._heap.append(value)
        self._heapify_up(len(self._heap) - 1)

    def _heapify_up(self, i):
        while i > 0 and self._heap[i] < self._heap[self._parent(i)]:
            p = self._parent(i)
            self._heap[i], self._heap[p] = (
                self._heap[p], self._heap[i]
            )
            i = p

    def extract_min(self):
        """Menghapus dan mengembalikan elemen terkecil."""
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")

        min_val = self._heap[0]
        last_val = self._heap.pop()

        if not self.is_empty():
            self._heap[0] = last_val
            self._heapify_down(0)

        return min_val

    def _heapify_down(self, i):
        n = len(self._heap)

        while True:
            smallest = i
            left = self._left(i)
            right = self._right(i)

            if left < n and self._heap[left] < self._heap[smallest]:
                smallest = left

            if right < n and self._heap[right] < self._heap[smallest]:
                smallest = right

            if smallest == i:
                break

            self._heap[i], self._heap[smallest] = (
                self._heap[smallest], self._heap[i]
            )
            i = smallest

        
class MaxHeap:
    """Implementasi Max-Heap Kustom berbasis Array 1D."""

    def __init__(self):
        self._heap = []

    def __len__(self):
        return len(self._heap)

    def is_empty(self):
        return len(self._heap) == 0

    def _parent(self, i):
        return (i - 1) // 2

    def _left(self, i):
        return 2 * i + 1

    def _right(self, i):
        return 2 * i + 2

    def insert(self, value):
        self._heap.append(value)
        self._heapify_up(len(self._heap) - 1)

    def _heapify_up(self, i):
        while i > 0 and self._heap[i] > self._heap[self._parent(i)]:
            p = self._parent(i)
            self._heap[i], self._heap[p] = (
                self._heap[p], self._heap[i]
            )
            i = p

    def extract_max(self):
        if self.is_empty():
            raise IndexError("Heap Underflow: Heap kosong!")

        max_val = self._heap[0]
        last_val = self._heap.pop()

        if not self.is_empty():
            self._heap[0] = last_val
            self._heapify_down(0)

        return max_val

    def _heapify_down(self, i):
        n = len(self._heap)

        while True:
            largest = i
            left = self._left(i)
            right = self._right(i)

            if left < n and self._heap[left] > self._heap[largest]:
                largest = left

            if right < n and self._heap[right] > self._heap[largest]:
                largest = right

            if largest == i:
                break

            self._heap[i], self._heap[largest] = (
                self._heap[largest], self._heap[i]
            )
            i = largest


def heap_sort_ascending(data_list):
    """Mengurutkan daftar angka dari kecil ke besar menggunakan MinHeap."""
    heap = MinHeap()

    for item in data_list:
        heap.insert(item)

    sorted_result = []

    while not heap.is_empty():
        sorted_result.append(heap.extract_min())

    return sorted_result



class TaskPriorityQueue:
    """ADT Priority Queue untuk penjadwalan tugas CPU berbasis MinHeap."""

    def __init__(self):
        self._heap = MinHeap()
        self._counter = 0

    def is_empty(self):
        return self._heap.is_empty()

    def insert_task(self, priority, task_name):
        """Menambahkan tugas dengan angka prioritas lebih kecil berarti lebih tinggi."""
        self._heap.insert((priority, self._counter, task_name))
        self._counter += 1

    def get_highest_priority_task(self):
        """Mengambil dan menghapus tugas paling mendesak."""
        if self.is_empty():
            raise IndexError("Antrean tugas kosong!")

        priority, _, task_name = self._heap.extract_min()
        return (priority, task_name)




if __name__ == "__main__":
    print("=== IMPLEMENTASI MIN-HEAP ===")

    heap = MinHeap()
    angka = [40, 20, 60, 10, 50, 30]

    for item in angka:
        heap.insert(item)

    print("Data awal:", angka)
    print("Isi Array Min-Heap:", heap._heap)

    print("\nExtract Min pertama:", heap.extract_min())
    print("Array setelah extract:", heap._heap)

    print("\nExtract Min kedua:", heap.extract_min())
    print("Array setelah extract:", heap._heap)

    print("\n=== IMPLEMENTASI MAX-HEAP ===")

    max_heap = MaxHeap()
    data_max = [90, 80, 70, 30, 10, 60, 50]

    for item in data_max:
        max_heap.insert(item)

    print("Data awal:", data_max)
    print("Isi Array Max-Heap:", max_heap._heap)

    max_heap.insert(95)
    print("Setelah insert(95):", max_heap._heap)

    print("Extract Max pertama:", max_heap.extract_max())
    print("Array setelah extract:", max_heap._heap)

    print("\n=== HEAP SORT ASCENDING ===")

    data_sort = [38, 27, 43, 3, 9, 82, 10]
    print("Data sebelum sorting:", data_sort)
    print("Hasil Heap Sort:", heap_sort_ascending(data_sort))

    print("\n=== CPU TASK SCHEDULING ===")

    pq = TaskPriorityQueue()

    tasks = [
        (3, "Compile Kode User"),
        (1, "Interrupt Keyboard"),
        (5, "Update Antivirus"),
        (1, "Handle Memory Fault"),
        (2, "Render Frame UI")
    ]

    for priority, task_name in tasks:
        pq.insert_task(priority, task_name)

    print("Urutan eksekusi tugas:")

    while not pq.is_empty():
        priority, task_name = pq.get_highest_priority_task()
        print(f"Prioritas {priority}: {task_name}")
