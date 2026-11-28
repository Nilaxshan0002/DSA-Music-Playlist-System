# ===== NEW IMPLEMENTATION - Hash Map with O(1) search =====
# Internal representation completely changed!
# User code remains IDENTICAL - no changes needed!

class Playlist:
    """
    NEW IMPLEMENTATION using Dictionary (Hash Map) for O(1) search.
    The PUBLIC INTERFACE remains exactly the same.
    Users don't need to change a single line of their code!
    """
    
    def __init__(self, name):
        self.name = name
        # NEW: Using dictionary for O(1) lookup
        self.song_map = {}        # Hash map for fast search
        self.song_list = []       # Maintain order
        self.size = 0
    
    def add_song(self, title, artist, duration):
        """
        Add song - Still works, but internal storage changed.
        User code calling add_song() DOES NOT CHANGE!
        """
        song = Song(title, artist, duration)
        
        # Store in both structures (maintains order + fast search)
        self.song_list.append(song)
        self.song_map[title.lower()] = {
            'position': len(self.song_list),
            'song': song
        }
        self.size += 1
        # USER CODE DOES NOT CHANGE - they still just call add_song()
    
    def search_song_by_title(self, title):
        """
        SEARCH - NOW O(1) time complexity!
        Uses hash map for instant lookup.
        USER CALLS THE SAME METHOD NAME - no changes needed!
        """
        # Direct hash map lookup - O(1) instant!
        result = self.song_map.get(title.lower())
        if result:
            return result['position'], result['song']
        return -1, None
        # USER CODE DOES NOT CHANGE - same method signature!
    
    def get_all_songs(self):
        """
        Get all songs - Still works, returns same format.
        User code calling get_all_songs() DOES NOT CHANGE!
        """
        return self.song_list.copy()
        # USER CODE DOES NOT CHANGE - returns list of songs as before