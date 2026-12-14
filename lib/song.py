class Song:
    """Represents a song and tracks library-wide stats across all songs."""

    # Class attributes: shared by every Song instance
    count = 0            # total number of songs created
    genres = []          # unique genres across all songs
    artists = []         # unique artists across all songs
    genre_count = {}     # e.g. {"Rap": 5, "Rock": 1}
    artist_count = {}    # e.g. {"Beyonce": 17, "Jay-Z": 40}

    def __init__(self, name, artist, genre):
        # Instance attributes: unique to each song
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the class-level stats every time a song is created
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increment the total song count by one."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Add the genre only if it isn't already listed (no duplicates)."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Add the artist only if they aren't already listed (no duplicates)."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Increment the genre's tally, starting at 1 for a new genre."""
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Increment the artist's tally, starting at 1 for a new artist."""
        if artist in cls.artist_count:
            cls.artist_count[artist] += 1
        else:
            cls.artist_count[artist] = 1