from django.db import models
from django.utils import timezone
class Artist(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=200)
    image = models.URLField()
    description = models.TextField()
    url = models.URLField()

    def __str__(self):
        return self.name

class Song(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=200)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    lyric = models.TextField()
    image = models.URLField()
    url = models.URLField()

    def __str__(self):
        return self.name

class Comment(models.Model):
    song = models.ForeignKey(Song, on_delete=models.CASCADE, related_name='comments',default=2048584480)
    text = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'Comment by {self.song} on {self.created_at}'
