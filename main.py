from song import Song

song1 = Song("99 Problems", "Jay-Z", "Rap")
song2 = Song("Halo", "Beyonce", "Pop")
song3 = Song("Empire State of Mind", "Jay-Z", "Rap")

print(Song.count)         # 3
print(Song.genres)        # ['Rap', 'Pop']
print(Song.artists)       # ['Jay-Z', 'Beyonce']
print(Song.genre_count)   # {'Rap': 2, 'Pop': 1}
print(Song.artist_count)  # {'Jay-Z': 2, 'Beyonce': 1}