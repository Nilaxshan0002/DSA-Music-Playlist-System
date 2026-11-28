# ===== INTERNAL IMPLEMENTATION - HIDDEN FROM USER =====
# The user never writes or sees this complex code.
# This is handled by the ADT developer.

class PlaylistNode:
    """Complex internal structure - user never sees this"""
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None  # User doesn't need to know about this!

class Playlist:
    def add_song(self, title, artist, duration):
        """Complex implementation - user just calls add_song()"""
        # User doesn't need to understand this traversal logic!
        new_node = PlaylistNode(Song(title, artist, duration))
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            current = self.head
            while current.next:  # User doesn't need to know about while loops!
                current = current.next
            current.next = new_node
            new_node.prev = current
        self.size += 1
    
    def move_song(self, title, new_position):
        """Complex pointer manipulation - user just calls move_song()"""
        # User doesn't need to understand this complex logic!
        # Finding the node
        current = self.head
        current_pos = 1
        while current:
            if current.song.title == title:
                break
            current = current.next
            current_pos += 1
        
        # Removing the node (complex pointer updates)
        if current.prev:
            current.prev.next = current.next
        else:
            self.head = current.next
        
        if current.next:
            current.next.prev = current.prev
        else:
            self.tail = current.prev
        
        # Inserting at new position (even more complex pointer updates!)
        # ... many lines of complex code ...
        # USER NEVER SEES ANY OF THIS!