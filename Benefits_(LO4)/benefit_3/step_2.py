# ===== USER CODE - Currently using the slow O(n) search =====
# Users don't know the implementation is slow. They just want faster search!

my_playlist = Playlist("Large Collection")

# Add 100,000 songs to playlist
for i in range(100000):
    my_playlist.add_song(f"Song_{i}", f"Artist_{i}", 180)

# Search for a song - THIS IS SLOW (O(n) - up to 100,000 checks!)
position, song = my_playlist.search_song_by_title("Song_99999")
print(f"Found at position: {position}")

# Users are complaining that search is too slow!