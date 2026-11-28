import tracemalloc

def linear_space_copy(songs_list):
    """
    This function demonstrates O(n) space complexity.
    It creates a new copy of the playlist, requiring extra memory.
    """
    tracemalloc.start()
    start_memory, _ = tracemalloc.get_traced_memory()
    
    # This creates a new array - O(n) extra space
    songs_copy = songs_list.copy()
    
    # Perform some operation on the copy
    shuffled = []
    for song in songs_copy:
        shuffled.append(song)
    
    end_memory, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    memory_used = (end_memory - start_memory) / 1024  # KB
    return memory_used


print("\n" + "=" * 60)
print("SPACE COMPLEXITY DEMONSTRATION - O(n) Linear Space")
print("=" * 60)

for size in sizes:
    # Create a test playlist
    test_playlist = [f"Song_{i}" for i in range(size)]
    
    memory_used = linear_space_copy(test_playlist)
    
    print(f"Playlist size: {size:6d} songs | Memory used: {memory_used:.2f} KB | O(n) space")

print("\nCONCLUSION: As playlist size doubles, memory usage roughly doubles (O(n) growth)")