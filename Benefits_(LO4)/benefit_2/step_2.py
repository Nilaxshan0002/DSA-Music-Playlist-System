# ===== USER CODE - SIMPLE AND EASY TO UNDERSTAND =====
# The user does NOT need to understand linked list internals!

def create_my_playlist():
    """A user creates their playlist using simple method calls"""
    
    # Create playlist - user just calls constructor
    my_playlist = Playlist("Workout Hits")
    
    # Add songs - user just calls add_song()
    my_playlist.add_song("Eye of the Tiger", "Survivor", 240)
    my_playlist.add_song("Danger Zone", "Kenny Loggins", 210)
    my_playlist.add_song("We Will Rock You", "Queen", 125)
    my_playlist.add_song("Thunderstruck", "AC/DC", 292)
    
    # Move a song to top - user just calls move_song()
    my_playlist.move_song("Thunderstruck", 1)
    
    # Get all songs - user just calls get_all_songs()
    all_songs = my_playlist.get_all_songs()
    print(f"Total songs: {len(all_songs)}")
    
    # Play sequentially - user just calls play_sequential()
    my_playlist.play_sequential()
    
    # Play shuffled - user just calls play_shuffled()
    my_playlist.play_shuffled()
    
    # Remove a song - user just calls remove_song()
    my_playlist.remove_song("Danger Zone")
    
    return my_playlist

# THE USER NEVER NEEDS TO KNOW:
# - What a Node is
# - What 'next' and 'prev' pointers are
# - How to traverse a linked list
# - How to handle edge cases (empty list, head removal, tail removal)
# - How memory allocation works