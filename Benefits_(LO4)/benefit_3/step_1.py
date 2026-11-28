# ===== ORIGINAL IMPLEMENTATION - Singly Linked List with O(n) search =====

class PlaylistNode:
    def __init__(self, song):
        self.song = song
        self.next = None


class Playlist:
    def __init__(self, name):
        self.name = name
        self.head = None
        self.size = 0
    
    def add_song(self, title, artist, duration):
        """Add song - O(1) at end"""
        new_node = PlaylistNode(Song(title, artist, duration))
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.size += 1
    
    def search_song_by_title(self, title):
        """
        SEARCH - O(n) time complexity.
        For 100,000 songs, worst case checks 100,000 songs.
        This is becoming too slow for large playlists!
        """
        current = self.head
        position = 1
        while current:
            if current.song.title.lower() == title.lower():
                return position, current.song
            current = current.next
            position += 1
        return -1, None
    
    def get_all_songs(self):
        """Get all songs - O(n)"""
        songs = []
        current = self.head
        while current:
            songs.append(current.song)
            current = current.next
        return songs