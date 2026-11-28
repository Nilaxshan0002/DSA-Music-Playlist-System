# ===== USER CODE - IDENTICAL TO BEFORE! =====
# Users don't need to change ANYTHING!
# They just benefit from faster search automatically!

my_playlist = Playlist("Large Collection")

# Add 100,000 songs - SAME CODE as before!
for i in range(100000):
    my_playlist.add_song(f"Song_{i}", f"Artist_{i}", 180)

# Search for a song - SAME CODE as before, but NOW FAST (O(1))!
position, song = my_playlist.search_song_by_title("Song_99999")
print(f"Found at position: {position}")

# THE USER DOES NOT KNOW OR CARE THAT THE INTERNAL IMPLEMENTATION CHANGED!
# Their code works exactly the same way, but now performance is excellent!