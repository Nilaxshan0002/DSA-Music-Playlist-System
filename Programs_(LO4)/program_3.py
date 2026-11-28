"""
Program 3: Stack ADT Demonstration
This program shows the characteristics of using a Stack for a playlist
Note: Stack is NOT ideal for playlists (LIFO restriction)
"""

import time
import random

class StackPlaylist:
    def __init__(self):
        self.stack = []  # Python list acting as a stack
        self.size = 0
    
    def push_song(self, title, artist, duration):
        """Add a song to the top of the stack (push operation)"""
        start_time = time.time()
        self.stack.append({"title": title, "artist": artist, "duration": duration})
        self.size += 1
        end_time = time.time()
        return end_time - start_time
    
    def pop_song(self):
        """Remove the most recently added song (pop operation)"""
        start_time = time.time()
        if self.stack:
            song = self.stack.pop()
            self.size -= 1
            end_time = time.time()
            return song, end_time - start_time
        end_time = time.time()
        return None, end_time - start_time
    
    def peek_song(self):
        """View the top song without removing it"""
        start_time = time.time()
        if self.stack:
            end_time = time.time()
            return self.stack[-1], end_time - start_time
        end_time = time.time()
        return None, end_time - start_time
    
    def search_song(self, title):
        """Search for a song (requires checking all elements)"""
        start_time = time.time()
        for i, song in enumerate(self.stack):
            if song["title"].lower() == title.lower():
                end_time = time.time()
                return len(self.stack) - i, end_time - start_time  # Position from top
        end_time = time.time()
        return -1, end_time - start_time
    
    def remove_song_by_title(self, title):
        """
        Remove a song by title - NOT efficient for stacks
        Requires creating a temporary stack
        """
        start_time = time.time()
        temp_stack = []
        found = False
        
        while self.stack:
            song = self.stack.pop()
            if song["title"].lower() == title.lower():
                found = True
                break
            temp_stack.append(song)
        
        # Push back the remaining songs
        while temp_stack:
            self.stack.append(temp_stack.pop())
        
        if found:
            self.size -= 1
        
        end_time = time.time()
        return found, end_time - start_time
    
    def display(self):
        """Display all songs (from bottom to top)"""
        for i, song in enumerate(self.stack):
            print(f"{i+1}. {song['title']} by {song['artist']} ({song['duration']}s)")
    
    def display_reverse(self):
        """Display songs in LIFO order (top to bottom)"""
        for i, song in enumerate(reversed(self.stack)):
            print(f"{i+1}. {song['title']} by {song['artist']} ({song['duration']}s)")


def test_stack_playlist():
    print("=" * 60)
    print("TESTING STACK PLAYLIST (LIFO - NOT RECOMMENDED FOR PLAYLISTS)")
    print("=" * 60)
    
    playlist = StackPlaylist()
    
    # Test 1: Pushing songs (adding to stack)
    print("\n1. Pushing 10 songs onto stack...")
    for i in range(1, 11):
        time_taken = playlist.push_song(f"Song {i}", f"Artist {i}", i * 30)
        print(f"   Pushed Song {i} - Time: {time_taken:.6f} seconds")
    
    # Test 2: Display in original order (bottom to top)
    print("\n2. Displaying playlist (bottom to top):")
    playlist.display()
    
    # Test 3: Display in LIFO order (top to bottom - how a stack would play)
    print("\n3. Displaying playlist in LIFO order (top to bottom):")
    playlist.display_reverse()
    
    # Test 4: Searching for a song
    print("\n4. Searching for 'Song 3'...")
    position, time_taken = playlist.search_song("Song 3")
    print(f"   Found from top position {position} - Time: {time_taken:.6f} seconds")
    
    # Test 5: Removing a song (complex operation in stack)
    print("\n5. Removing 'Song 3' (requires temporary stack)...")
    found, time_taken = playlist.remove_song_by_title("Song 3")
    print(f"   Removal successful: {found} - Time: {time_taken:.6f} seconds")
    
    # Test 6: Pop operation (removing most recent)
    print("\n6. Popping top song (most recent)...")
    song, time_taken = playlist.pop_song()
    print(f"   Popped: {song['title']} if song else 'None' - Time: {time_taken:.6f} seconds")
    
    # Test 7: Peek operation (view top)
    print("\n7. Peeking at top song...")
    song, time_taken = playlist.peek_song()
    print(f"   Top song: {song['title'] if song else 'None'} - Time: {time_taken:.6f} seconds")
    
    return playlist


if __name__ == "__main__":
    test_stack_playlist()