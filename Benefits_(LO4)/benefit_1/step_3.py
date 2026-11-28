# ===== NEW INTERNAL IMPLEMENTATION (STILL HIDDEN FROM USERS) =====
# Users see NO difference. Their code continues to work without any changes.

class PlaylistNode:
    """Doubly Linked List Node - Has both 'next' and 'prev' pointers"""
    def __init__(self, song):
        self.song = song
        self.next = None   # Forward pointer
        self.prev = None   # Backward pointer (NEW!)


class Playlist:
    """Playlist ADT implemented with Doubly Linked List - NEW IMPLEMENTATION"""
    
    def __init__(self, name):
        self.name = name
        self.head = None
        self.tail = None
        self.size = 0
        # THE PUBLIC INTERFACE REMAINS EXACTLY THE SAME
    
    def add_song(self, song):
        """Public method - SAME SIGNATURE as before"""
        new_node = PlaylistNode(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail  # NEW: Set backward pointer
            self.tail = new_node
        self.size += 1
        # USER CODE DOES NOT CHANGE - they still just call add_song()
    
    def get_previous_song(self, title):
        """
        In Doubly Linked List, getting previous song is FAST (O(1))
        Direct access using the 'prev' pointer!
        """
        if self.head is None:
            return None
        
        current = self.head
        while current:
            if current.song.title == title:
                # Direct access to previous node using 'prev' pointer
                return current.prev.song if current.prev else None
            current = current.next
        return None
        # USER CODE DOES NOT CHANGE - they still just call get_previous_song()
    
    def display(self):
        """Display all songs - SAME as before"""
        current = self.head
        while current:
            print(f"🎵 {current.song.title}")
            current = current.next
    
    def display_backward(self):
        """NEW METHOD - Can now display in reverse order!"""
        current = self.tail
        while current:
            print(f"🎵 {current.song.title} (reverse)")
            current = current.prev