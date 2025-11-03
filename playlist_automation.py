from dotenv import load_dotenv
import os

import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()



scope = "playlist-modify-private"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    scope=scope,
    client_id=os.getenv('CLIENT_ID'),
    client_secret=os.getenv('CLIENT_SECRET'),
    redirect_uri=os.getenv('REDIRECT_URI')
    ))

user_id = sp.current_user()['id']

#testing

playlist = sp.user_playlist_create(
    user=user_id,
    name="IT WORKED",
    public=False,
    collaborative=False,
    description="Playlist created from my Python script :)"
)

result = sp.search(q="Out on a limb", type="track", limit=2)

track_id = result['tracks']['items'][0]['id']

sp.playlist_add_items(playlist_id=playlist['id'], items=[track_id])


