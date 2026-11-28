"""
Program 1: Array ADT Demonstration
This program shows the characteristics of using an Array for a simple playlist
"""

import time
import random

class ArrayPlaylist:
    def __init__(self):
        self.songs = []  # Python list acting as an array
        self.size = 0
    
    def add_song(self, title, artist, duration):
        """Add a song to the end of the array"""
        start_time = time.time()
        self.songs.append({"title": title, "artist": artist, "duration": duration})
        self.size += 1
        end_time = time.time()
        return end_time - start_time
    
    def add_song_at_position(self, title, artist, duration, position):
        """Add a song at a specific position (shifts elements)"""
        start_time = time.time()
        self.songs.insert(position - 1, {"title": title, "artist": artist, "duration": duration})
        self.size += 1
        end_time = time.time()
        return end_time - start_time
    
    def remove_song_by_title(self, title):
        """Remove a song by title (requires searching)"""
        start_time = time.time()
        for i, song in enumerate(self.songs):
            if song["title"].lower() == title.lower():
                self.songs.pop(i)
                self.size -= 1
                end_time = time.time()
                return end_time - start_time
        end_time = time.time()
        return end_time - start_time
    
    def search_song(self, title):
        """Search for a song by title"""
        start_time = time.time()
        for i, song in enumerate(self.songs):
            if song["title"].lower() == title.lower():
                end_time = time.time()
                return i + 1, end_time - start_time
        end_time = time.time()
        return -1, end_time - start_time
    
    def display(self):
        """Display all songs"""
        for i, song in enumerate(self.songs):
            print(f"{i+1}. {song['title']} by {song['artist']} ({song['duration']}s)")
    
    def get_all_songs(self):
        return self.songs.copy()


def test_array_playlist():
    print("=" * 60)
    print("TESTING ARRAY PLAYLIST")
    print("=" * 60)
    
    playlist = ArrayPlaylist()
    
    # Test 1: Adding songs
    print("\n1. Adding 10 songs...")
    for i in range(1, 11):
        time_taken = playlist.add_song(f"Song {i}", f"Artist {i}", i * 30)
        print(f"   Added Song {i} - Time: {time_taken:.6f} seconds")
    
    # Test 2: Adding a song in the middle
    print("\n2. Adding a song at position 5...")
    time_taken = playlist.add_song_at_position("New Song", "New Artist", 180, 5)
    print(f"   Time taken: {time_taken:.6f} seconds")
    
    # Test 3: Searching for a song
    print("\n3. Searching for 'Song 3'...")
    position, time_taken = playlist.search_song("Song 3")
    print(f"   Found at position {position} - Time: {time_taken:.6f} seconds")
    
    # Test 4: Removing a song
    print("\n4. Removing 'Song 3'...")
    time_taken = playlist.remove_song_by_title("Song 3")
    print(f"   Time taken: {time_taken:.6f} seconds")
    
    # Test 5: Display all songs
    print("\n5. Current playlist:")
    playlist.display()
    
    return playlist


if __name__ == "__main__":
    test_array_playlist()