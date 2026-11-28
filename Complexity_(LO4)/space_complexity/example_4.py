import tracemalloc
import sys

def compare_data_structures():
    """
    This function compares space complexity of different data structures.
    """
    print("\n" + "=" * 60)
    print("COMPARING SPACE USAGE OF DIFFERENT DATA STRUCTURES")
    print("=" * 60)
    
    size = 1000  # Use 1000 songs for comparison
    
    # 1. Array (Python List) - stores only the data
    tracemalloc.start()
    array_playlist = [f"Song_{i}" for i in range(size)]
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"\nArray (List) - stores only data: {current / 1024:.2f} KB")
    
    # 2. Linked List style - stores data + next pointers
    class Node:
        def __init__(self, title):
            self.title = title
            self.next = None
    
    tracemalloc.start()
    head = Node("Song_0")
    current_node = head
    for i in range(1, size):
        new_node = Node(f"Song_{i}")
        current_node.next = new_node
        current_node = new_node
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"Linked List - data + next pointer: {current / 1024:.2f} KB")
    print("   (Uses extra memory for 'next' pointers)")
    
    # 3. Dictionary (Hash Table) - stores data + hash index overhead
    tracemalloc.start()
    dict_playlist = {}
    for i in range(size):
        dict_playlist[f"Song_{i}"] = i
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"Dictionary - data + hash table overhead: {current / 1024:.2f} KB")
    print("   (Uses more memory but provides O(1) search)")


compare_data_structures()