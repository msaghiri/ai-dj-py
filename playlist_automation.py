from dotenv import load_dotenv
import os

import spotipy
from spotipy.oauth2 import SpotifyOAuth

import pylast

import time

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

#genre = input("Insert a genre: ")

example_song_id = '6pf7fmrtYcA4WpqTksuh68' #save this as a reference track

network = pylast.LastFMNetwork(
    api_key=os.getenv('LAST_FM_API_KEY'),
    api_secret=os.getenv('LAST_FM_SHARED_SECRET')
)
