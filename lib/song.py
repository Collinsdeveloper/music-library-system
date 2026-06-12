class Song:
    count = 0
    artists = set()
    genres = set()
    genre_count = {}
    artist_count = {}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        Song.count += 1

        Song.artists.add(artist)
        Song.genres.add(genre)

        Song.genre_count[genre] = Song.genre_count.get(genre, 0) + 1
        Song.artist_count[artist] = Song.artist_count.get(artist, 0) + 1

    @classmethod
    def get_count(cls):
        return cls.count

    @classmethod
    def get_artists(cls):
        return list(cls.artists)

    @classmethod
    def get_genres(cls):
        return list(cls.genres)

    @classmethod
    def songs_by_artist(cls, artist):
        return cls.artist_count.get(artist, 0)

    @classmethod
    def songs_by_genre(cls, genre):
        return cls.genre_count.get(genre, 0)
