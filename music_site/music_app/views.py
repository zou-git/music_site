from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Song, Artist, Comment
from .forms import CommentForm
from django.core.paginator import Paginator
from django.db.models import Q
from django.utils.timezone import now
from datetime import datetime
import json

def song_list(request):
    song_list = Song.objects.all()
    paginator = Paginator(song_list, 100)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'music_app/song_list.html', {'page_obj': page_obj})

def song_detail(request, pk):
    song = get_object_or_404(Song, pk=pk)
    comments = song.comments.all().order_by('-created_at')
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.song = song
            comment.save()
            return redirect('song_detail', pk=song.pk)
    else:
        form = CommentForm()
    return render(request, 'music_app/song_detail.html', {'song': song, 'comments': comments, 'form': form})

def artist_list(request):
    artist_list = Artist.objects.all()
    paginator = Paginator(artist_list, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'music_app/artist_list.html', {'page_obj': page_obj})

def artist_detail(request, pk):
    artist = get_object_or_404(Artist, pk=pk)
    songs = artist.song_set.all()
    return render(request, 'music_app/artist_detail.html', {'artist': artist, 'songs': songs})

def search(request):
    if 'q' not in request.GET or not request.GET['q'].strip():
        if 'search_start_time' in request.session:
            del request.session['search_start_time']
        if 'search_time' in request.session:
            del request.session['search_time']
        return render(request, 'music_app/search.html')
    search_type = request.GET.get('type', 'song')
    if 'search_start_time' not in request.session or 'page' not in request.GET:
        request.session['search_start_time'] = now().isoformat()
    start_time = datetime.fromisoformat(request.session['search_start_time'])
    query = request.GET.get('q', '').strip()
    if search_type == 'song':
        results = Song.objects.filter(Q(name__icontains=query) | Q(artist__name__icontains=query) | Q(lyric__icontains=query))
    elif search_type == 'artist':
        results = Artist.objects.filter(Q(name__icontains=query) | Q(description__icontains=query))
    paginator = Paginator(results, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    search_time = (now() - start_time).total_seconds()
    if 'search_time' not in request.session or 'page' not in request.GET:
        request.session['search_time'] = search_time
    return render(request, 'music_app/search_results.html', {'page_obj': page_obj, 'query': query, 'search_type': search_type, 'search_time': request.session.get('search_time', 0)})

def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, pk=comment_id)
    song = comment.song
    comment.delete()
    return redirect('song_detail', pk=song.pk)