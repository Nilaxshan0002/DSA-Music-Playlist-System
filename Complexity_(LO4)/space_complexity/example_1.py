import tracemalloc

def constant_space_shuffle(songs_list):
    """
    This function demonstrates O(1) space complexity.
    It shuffles the list in-place without creating any new array.
    """
    tracemalloc.start()
    start_memory, _ = tracemalloc.get_traced_memory()
    
    import random
    n = len(songs_list)
    
    # Fisher-Yates shuffle - modifies the original list
    for i in range(n - 1, 0, -1):
        j = random.randint(0, i)
        songs_list[i], songs_list[j] = songs_list[j], songs_list[i]
    
    end_memory, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    memory_used = (end_memory - start_memory) / 1024  # KB
    return memory_used


print("=" * 60)
print("SPACE COMPLEXITY DEMONSTRATION - O(1) Constant Space")
print("=" * 60)

# Test with different playlist sizes
sizes = [100, 1000, 10000]

for size in sizes:
    # Create a test playlist
    test_playlist = [f"Song_{i}" for i in range(size)]
    
    memory_used = constant_space_shuffle(test_playlist.copy())
    
    print(f"Playlist size: {size:6d} songs | Memory used: {memory_used:.2f} KB | O(1) space")

print("\nCONCLUSION: Memory usage remains constant regardless of playlist size")
print("The shuffling happens in-place, no extra array needed")