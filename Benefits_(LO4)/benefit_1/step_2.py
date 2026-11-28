# ===== USER CODE (DOES NOT CARE ABOUT INTERNAL IMPLEMENTATION) =====
# This code works exactly the same whether we use Singly or Doubly Linked List

from flask import Flask, render_template

app = Flask(__name__)

# Create a playlist - user just calls the constructor
my_playlist = Playlist("My Favorites")

# Add songs - user just calls add_song()
my_playlist.add_song(Song("Eye of the Tiger", "Survivor", 240))
my_playlist.add_song(Song("Danger Zone", "Kenny Loggins", 210))
my_playlist.add_song(Song("We Will Rock You", "Queen", 125))

# Display playlist - user just calls display()
my_playlist.display()

# Search for previous song - user just calls get_previous_song()
prev_song = my_playlist.get_previous_song("We Will Rock You")
print(f"Previous song is: {prev_song.title}")

# THE USER CODE ABOVE WORKS IDENTICALLY WITH BOTH IMPLEMENTATIONS!