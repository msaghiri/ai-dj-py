from dotenv import load_dotenv
import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import pylast
from tqdm import tqdm
import random
load_dotenv()

scope = "playlist-modify-private"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    scope=scope,
    client_id=os.getenv('CLIENT_ID'),
    client_secret=os.getenv('CLIENT_SECRET'),
    redirect_uri=os.getenv('REDIRECT_URI')
    ))

user_id = sp.current_user()['id']

network = pylast.LastFMNetwork(
    api_key=os.getenv('LAST_FM_API_KEY'),
    api_secret=os.getenv('LAST_FM_SHARED_SECRET')
)

base_artists = input("Input up to five different artists that you listen to (this will also help us discover other artists you might like): ")
base_artists = [item.strip() for item in base_artists.split(",")]


final_artist_list = []
smaller_artist_list = []
popular_artist_list = []

print("Evaluating Artists...")
for artist_name in base_artists:
    artist = network.get_artist(artist_name=artist_name)
    similar = artist.get_similar(limit=50)

    final_artist_list += similar


for artist in tqdm(final_artist_list):
    artist_item = artist.item
    artist_match = artist.match

    artist_tuple = (artist_item, artist_match)

    if artist_match >= 0.4:
        listener_count = artist_item.get_listener_count()
        if listener_count >= 500000:
            popular_artist_list.append(artist_tuple)
        else:
            smaller_artist_list.append(artist_tuple)
    
print("Finished.")

smaller_artist_list = sorted(smaller_artist_list, key=lambda artist: artist[1], reverse=True)
popular_artist_list = sorted(popular_artist_list, key=lambda artist: artist[1], reverse=True)

print(f"Found {len(popular_artist_list)} popular artists that you might like...")
print(f"Found {len(smaller_artist_list)} smaller artists that you might like...")


new_artists_list = smaller_artist_list[:10] + popular_artist_list[:10]

final_tracks_list = []

for artist_tuple in tqdm(new_artists_list):
    artist = artist_tuple[0]
    tracks = artist.get_top_tracks(limit=30)
    popular_tracks = tracks[:10]
    deeper_cuts = tracks[10:]

    final_set = random.sample(popular_tracks, 3) + random.sample(deeper_cuts, 5)
    final_tracks_list += final_set


for track in final_tracks_list:
    print(track.item)


