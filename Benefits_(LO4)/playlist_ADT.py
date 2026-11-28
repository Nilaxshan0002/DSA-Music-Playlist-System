"""
Complete Example: Implementation-Independent Playlist ADT
This example shows how all three benefits work together.
"""

class Song:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration


class Playlist:
    """
    This is the PUBLIC INTERFACE (Benefit 2 - Reduced Complexity)
    Users only need to learn these methods.
    """
    
    def __init__(self, name):
        """Create a new playlist"""
        # INTERNAL IMPLEMENTATION (can change anytime - Benefit 1 & 3)
        self.name = name
        self._songs = []  # Using list internally (can change to linked list later!)
    
    def add_song(self, title, artist, duration):
        """Add a song to the playlist - PUBLIC METHOD"""
        # Implementation can change without affecting users
        self._songs.append(Song(title, artist, duration))
    
    def search_song(self, title):
        """Search for a song by title - PUBLIC METHOD"""
        # This implementation can be optimized later (Benefit 3)
        for i, song in enumerate(self._songs):
            if song.title.lower() == title.lower():
                return i + 1
        return -1
    
    def remove_song(self, title):
        """Remove a song by title - PUBLIC METHOD"""
        for i, song in enumerate(self._songs):
            if song.title.lower() == title.lower():
                self._songs.pop(i)
                return True
        return False
    
    def get_all_songs(self):
        """Get all songs - PUBLIC METHOD"""
        return self._songs.copy()
    
    def get_size(self):
        """Get number of songs - PUBLIC METHOD"""
        return len(self._songs)


# ===== USER CODE - Simple and clean, uses only the public interface =====
# This code works regardless of how Playlist is implemented internally!

def main():
    # Create playlist - Benefit 2: Simple interface
    my_playlist = Playlist("My Favorites")
    
    # Add songs - Benefit 2: Simple method calls
    my_playlist.add_song("Eye of the Tiger", "Survivor", 240)
    my_playlist.add_song("Danger Zone", "Kenny Loggins", 210)
    my_playlist.add_song("We Will Rock You", "Queen", 125)
    
    # Search - Benefit 2: Simple method call
    position = my_playlist.search_song("Danger Zone")
    print(f"Song found at position: {position}")
    
    # Get all songs - Benefit 2: Simple method call
    songs = my_playlist.get_all_songs()
    print(f"Total songs: {len(songs)}")
    
    # Remove a song - Benefit 2: Simple method call
    my_playlist.remove_song("We Will Rock You")
    print(f"Remaining songs: {my_playlist.get_size()}")
    
    # THE USER NEVER NEEDS TO KNOW:
    # - How songs are stored internally
    # - Whether it's an array, linked list, or hash map
    # - How search works internally
    # - How memory is managed


if __name__ == "__main__":
    main()