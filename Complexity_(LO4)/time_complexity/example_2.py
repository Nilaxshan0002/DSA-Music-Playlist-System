import time

def constant_time_access(songs_list, index):
    """
    This function demonstrates O(1) time complexity.
    Accessing by index takes the same time regardless of list size.
    """
    start_time = time.time()
    
    song = songs_list[index]
    
    end_time = time.time()
    return song, (end_time - start_time) * 1000


print("\n" + "=" * 60)
print("TIME COMPLEXITY DEMONSTRATION - O(1) Constant Time Access")
print("=" * 60)

# Test with different playlist sizes
for size in sizes:
    # Create a test playlist
    test_playlist = []
    for i in range(size):
        test_playlist.append({'title': f'Song_{i}', 'artist': 'Test Artist'})
    
    # Access the first element (always O(1))
    song, time_taken = constant_time_access(test_playlist, 0)
    
    print(f"Playlist size: {size:6d} songs | Time taken: {time_taken:.4f} ms | Song: {song['title']}")

print("\nCONCLUSION: Time remains constant regardless of playlist size (O(1) growth)")