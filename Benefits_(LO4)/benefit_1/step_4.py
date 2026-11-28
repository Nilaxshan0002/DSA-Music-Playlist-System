# ===== USER CODE - COMPLETELY UNCHANGED AFTER IMPLEMENTATION CHANGE =====
# This is the SAME code that worked with Singly Linked List.
# It works IDENTICALLY with Doubly Linked List!

my_playlist = Playlist("My Favorites")  # Still works

my_playlist.add_song(Song("Eye of the Tiger", "Survivor", 240))  # Still works
my_playlist.add_song(Song("Danger Zone", "Kenny Loggins", 210))  # Still works

my_playlist.display()  # Still works - shows songs in order

prev_song = my_playlist.get_previous_song("Danger Zone")  # Still works - now faster!
print(f"Previous song is: {prev_song.title}")

# THE USER DOES NOT KNOW OR CARE THAT THE INTERNAL IMPLEMENTATION CHANGED!