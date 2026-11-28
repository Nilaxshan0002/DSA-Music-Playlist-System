import time

def linear_search_song(songs_list, target_title):
    """
    This function demonstrates O(n) time complexity.
    As the number of songs grows, the search time grows proportionally.
    """
    start_time = time.time()
    
    for i, song in enumerate(songs_list):
        if song['title'].lower() == target_title.lower():
            end_time = time.time()
            return i + 1, (end_time - start_time) * 1000  # Return position and time in ms
    
    end_time = time.time()
    return -1, (end_time - start_time) * 1000


# Demonstration with different playlist sizes
print("=" * 60)
print("TIME COMPLEXITY DEMONSTRATION - O(n) Linear Search")
print("=" * 60)

# Test with different playlist sizes
sizes = [100, 1000, 10000, 50000]

for size in sizes:
    # Create a test playlist
    test_playlist = []
    for i in range(size):
        test_playlist.append({'title': f'Song_{i}', 'artist': 'Test Artist'})
    
    # Search for the last song (worst case - O(n))
    position, time_taken = linear_search_song(test_playlist, f'Song_{size-1}')
    
    print(f"Playlist size: {size:6d} songs | Time taken: {time_taken:.4f} ms | Found at position: {position}")

print("\nCONCLUSION: As playlist size doubles, time roughly doubles (O(n) growth)")