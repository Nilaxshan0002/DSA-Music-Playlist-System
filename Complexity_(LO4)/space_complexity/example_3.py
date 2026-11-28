import tracemalloc

def quadratic_space_matrix(songs_list):
    """
    This function demonstrates O(n²) space complexity.
    It creates an n x n matrix, which uses memory that grows quadratically.
    """
    n = len(songs_list)
    
    tracemalloc.start()
    start_memory, _ = tracemalloc.get_traced_memory()
    
    # This creates an n x n matrix - O(n²) extra space
    matrix = [[0] * n for _ in range(n)]
    
    # Fill the matrix (simulating song comparisons)
    for i in range(n):
        for j in range(n):
            matrix[i][j] = 1 if i == j else 0
    
    end_memory, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    memory_used = (end_memory - start_memory) / 1024  # KB
    return memory_used


print("\n" + "=" * 60)
print("SPACE COMPLEXITY DEMONSTRATION - O(n²) Quadratic Space")
print("=" * 60)

# Test with smaller sizes because O(n²) memory grows very fast
small_sizes = [10, 20, 40, 80, 160]

for size in small_sizes:
    # Create a test playlist
    test_playlist = [f"Song_{i}" for i in range(size)]
    
    try:
        memory_used = quadratic_space_matrix(test_playlist)
        print(f"Playlist size: {size:6d} songs | Memory used: {memory_used:.2f} KB | O(n²) space")
    except MemoryError:
        print(f"Playlist size: {size:6d} songs | Memory used: TOO LARGE - Memory Error")

print("\nCONCLUSION: When size doubles, memory quadruples (O(n²) growth)")
print("This is why O(n²) space algorithms are avoided for large datasets")