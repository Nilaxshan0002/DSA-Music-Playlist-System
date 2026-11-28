"""
Program 2: Linked List ADT Demonstration
This program shows the characteristics of using a Singly Linked List for a playlist
"""

import time
import random

class Node:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration
        self.next = None

class LinkedListPlaylist:
    def __init__(self):
        self.head = None
        self.size = 0
    
    def add_song(self, title, artist, duration):
        """Add a song to the end of the linked list"""
        start_time = time.time()
        new_node = Node(title, artist, duration)
        
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        
        self.size += 1
        end_time = time.time()
        return end_time - start_time
    
    def add_song_at_position(self, title, artist, duration, position):
        """Add a song at a specific position"""
        start_time = time.time()
        new_node = Node(title, artist, duration)
        
        if position == 1:
            new_node.next = self.head
            self.head = new_node
        else:
            current = self.head
            for _ in range(position - 2):
                current = current.next
            new_node.next = current.next
            current.next = new_node
        
        self.size += 1
        end_time = time.time()
        return end_time - start_time
    
    def remove_song_by_title(self, title):
        """Remove a song by title"""
        start_time = time.time()
        
        if self.head is None:
            end_time = time.time()
            return end_time - start_time
        
        if self.head.title.lower() == title.lower():
            self.head = self.head.next
            self.size -= 1
            end_time = time.time()
            return end_time - start_time
        
        current = self.head
        while current.next:
            if current.next.title.lower() == title.lower():
                current.next = current.next.next
                self.size -= 1
                end_time = time.time()
                return end_time - start_time
            current = current.next
        
        end_time = time.time()
        return end_time - start_time
    
    def search_song(self, title):
        """Search for a song by title"""
        start_time = time.time()
        current = self.head
        position = 1
        
        while current:
            if current.title.lower() == title.lower():
                end_time = time.time()
                return position, end_time - start_time
            current = current.next
            position += 1
        
        end_time = time.time()
        return -1, end_time - start_time
    
    def display(self):
        """Display all songs"""
        current = self.head
        position = 1
        while current:
            print(f"{position}. {current.title} by {current.artist} ({current.duration}s)")
            current = current.next
            position += 1
    
    def get_all_songs(self):
        songs = []
        current = self.head
        while current:
            songs.append({"title": current.title, "artist": current.artist, "duration": current.duration})
            current = current.next
        return songs


def test_linkedlist_playlist():
    print("=" * 60)
    print("TESTING LINKED LIST PLAYLIST")
    print("=" * 60)
    
    playlist = LinkedListPlaylist()
    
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
    test_linkedlist_playlist()