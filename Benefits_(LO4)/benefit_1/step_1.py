# ===== INTERNAL IMPLEMENTATION (HIDDEN FROM USERS) =====
# Users never see this code. They only see the public methods.

class PlaylistNode:
    """Singly Linked List Node - Only has 'next' pointer"""
    def __init__(self, song):
        self.song = song
        self.next = None   # Only forward pointer


class Playlist:
    """Playlist ADT implemented with Singly Linked List"""
    
    def __init__(self, name):
        self.name = name
        self.head = None
        self.tail = None
        self.size = 0
    
    def add_song(self, song):
        """Public method - users call this"""
        new_node = PlaylistNode(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
    
    def get_previous_song(self, title):
        """
        In Singly Linked List, getting previous song is SLOW (O(n))
        Must traverse from head to find the song and remember the previous node
        """
        if self.head is None:
            return None
        
        if self.head.song.title == title:
            return None  # No previous song
        
        current = self.head
        while current.next:
            if current.next.song.title == title:
                return current.song
            current = current.next
        return None
    
    def display(self):
        """Display all songs in forward direction only"""
        current = self.head
        while current:
            print(f"🎵 {current.song.title}")
            current = current.next