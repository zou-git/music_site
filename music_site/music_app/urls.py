from django.urls import path
from . import views

urlpatterns = [
    path('', views.song_list, name='song_list'),
    path('songs/<int:pk>/', views.song_detail, name='song_detail'),
    path('artists/', views.artist_list, name='artist_list'),
    path('artists/<int:pk>/', views.artist_detail, name='artist_detail'),
    path('search/', views.search, name='search'),
    path('delete_comment/<int:comment_id>/', views.delete_comment, name='delete_comment'),
]
