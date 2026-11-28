import time
import tracemalloc
import random

def analyze_algorithm_efficiency(playlist_size):
    """
    This function analyzes both time and space complexity together.
    It demonstrates the trade-off between time and space.
    """
    print("\n" + "=" * 60)
    print(f"ANALYZING ALGORITHM EFFICIENCY - Playlist Size: {playlist_size}")
    print("=" * 60)
    
    # Create a test playlist
    songs = [f"Song_{i}" for i in range(playlist_size)]
    
    # ========== APPROACH 1: Space-efficient (O(1) space, O(n) time) ==========
    print("\n[Approach 1: Space-efficient - Linear Search]")
    
    tracemalloc.start()
    start_memory, _ = tracemalloc.get_traced_memory()
    start_time = time.time()
    
    # Linear search (O(n) time)
    target = f"Song_{playlist_size-1}"
    found_index = -1
    for i, song in enumerate(songs):
        if song == target:
            found_index = i
            break
    
    end_time = time.time()
    end_memory, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    time_taken = (end_time - start_time) * 1000  # milliseconds
    memory_used = (end_memory - start_memory) / 1024  # KB
    
    print(f"   Time taken: {time_taken:.4f} ms")
    print(f"   Memory used: {memory_used:.2f} KB")
    print(f"   Time Complexity: O(n) - Linear")
    print(f"   Space Complexity: O(1) - Constant")
    
    # ========== APPROACH 2: Time-efficient (O(n) space, O(1) time) ==========
    print("\n[Approach 2: Time-efficient - Hash Table Lookup]")
    
    tracemalloc.start()
    start_memory, _ = tracemalloc.get_traced_memory()
    
    # Build hash table (O(n) space, one-time cost)
    song_index = {}
    for i, song in enumerate(songs):
        song_index[song] = i
    
    start_time = time.time()
    
    # Hash table lookup (O(1) time)
    found_index = song_index.get(target, -1)
    
    end_time = time.time()
    end_memory, _ = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    time_taken = (end_time - start_time) * 1000  # milliseconds
    memory_used = (end_memory - start_memory) / 1024  # KB
    
    print(f"   Time taken: {time_taken:.4f} ms")
    print(f"   Memory used: {memory_used:.2f} KB")
    print(f"   Time Complexity: O(1) - Constant")
    print(f"   Space Complexity: O(n) - Linear (for the hash table)")
    
    # ========== SUMMARY ==========
    print("\n" + "-" * 40)
    print("TRADE-OFF SUMMARY:")
    print("-" * 40)
    print("Approach 1: Uses less memory (O(1) space) but is slower (O(n) time)")
    print("Approach 2: Uses more memory (O(n) space) but is faster (O(1) time)")
    print("The right choice depends on your priorities!")


# Run the analysis for different playlist sizes
print("\n" + "=" * 70)
print("COMPLETE TIME AND SPACE COMPLEXITY ANALYSIS")
print("=" * 70)

for size in [100, 1000, 5000]:
    analyze_algorithm_efficiency(size)