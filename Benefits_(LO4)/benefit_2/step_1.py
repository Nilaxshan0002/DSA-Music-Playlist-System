# ===== PUBLIC INTERFACE - ALL THE USER NEEDS TO KNOW =====
# The user only needs to understand these 6 methods.
# They don't need to understand pointers, nodes, or traversal.

class Playlist:
    # These are the ONLY methods the user needs to learn
    
    def add_song(self, title, artist, duration):
        """Add a song to the playlist"""
        pass
    
    def remove_song(self, title):
        """Remove a song from the playlist"""
        pass
    
    def move_song(self, title, new_position):
        """Move a song to a new position"""
        pass
    
    def get_all_songs(self):
        """Get all songs in the playlist"""
        pass
    
    def play_sequential(self):
        """Play all songs in order"""
        pass
    
    def play_shuffled(self):
        """Play all songs in random order"""
        pass