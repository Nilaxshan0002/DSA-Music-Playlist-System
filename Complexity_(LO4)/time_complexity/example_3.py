import time

def quadratic_comparison(songs_list):
    """
    This function demonstrates O(n²) time complexity.
    It compares every song with every other song.
    Time grows quadratically as playlist size increases.
    """
    start_time = time.time()
    
    comparisons = 0
    for i in range(len(songs_list)):
        for j in range(len(songs_list)):
            comparisons += 1
            # Simulate some comparison operation
            if songs_list[i]['title'] == songs_list[j]['title']:
                pass
    
    end_time = time.time()
    return comparisons, (end_time - start_time) * 1000


print("\n" + "=" * 60)
print("TIME COMPLEXITY DEMONSTRATION - O(n²) Quadratic Time")
print("=" * 60)

# Test with smaller sizes because O(n²) becomes very slow
small_sizes = [100, 200, 400, 800]

for size in small_sizes:
    # Create a test playlist
    test_playlist = []
    for i in range(size):
        test_playlist.append({'title': f'Song_{i}', 'artist': 'Test Artist'})
    
    comparisons, time_taken = quadratic_comparison(test_playlist)
    
    print(f"Playlist size: {size:6d} songs | Time taken: {time_taken:.2f} ms | Comparisons: {comparisons}")

print("\nCONCLUSION: When size doubles, time quadruples (O(n²) growth)")
print("This is why O(n²) algorithms are avoided for large playlists")