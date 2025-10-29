from django.core.management.base import BaseCommand
import pandas as pd
from music_app.models import Artist, Song

class Command(BaseCommand):
    help = 'Load data from CSV files into the database'

    def handle(self, *args, **kwargs):
        artists_df = pd.read_csv('data//artist_info.csv')
        for _, row in artists_df.iterrows():
            artist, created = Artist.objects.get_or_create(
                id=row['id'],
                defaults={
                    'name': row['name'],
                    'image': row['image'],
                    'description': row['description'],
                    'url': row['url']
                }
            )

        songs_df = pd.read_csv('data//song_info.csv')
        for _, row in songs_df.iterrows():
            artist = Artist.objects.get(name=row['artist'])
            song, created = Song.objects.get_or_create(
                id=row['id'],
                defaults={
                    'name': row['name'],
                    'artist': artist,
                    'lyric': row['lyric'],
                    'image': row['image'],
                    'url': row['url']
                }
            )

        self.stdout.write(self.style.SUCCESS('Successfully loaded data'))
