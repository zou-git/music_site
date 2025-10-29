import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
import re

artist_df = pd.read_csv("artist_info.csv")
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
data = {
    'id': [],
    'name': [],
    'artist': [],
    'lyric': [],
    'image': [],
    'url': [],
    'comment': []
}
for artist_id in artist_df['id']:
    artist_url = "https://music.163.com/artist?id="+str(artist_id)
    artist_r = requests.get(artist_url,headers={"user-agent": user_agent})
    artist_soup = BeautifulSoup(artist_r.text, 'lxml')
    artist_name = artist_soup.find('h2', attrs={'class': 'sname f-thide sname-max'}).text
    tag = artist_soup.find('ul', attrs={'class': 'f-hide'})
    songs = list(tag.find_all('a'))
    for song in songs:
        song_id = song['href'].replace('/song?id=', '').strip()
        data['id'].append(song_id)
        song_name = song.text
        data['name'].append(song_name)
        data['artist'].append(artist_name)
        lyric_url = 'https://music.163.com/api/song/lyric?id='+song_id+'&lv=1&kv=1&tv=-1'
        lyric_r = requests.get(lyric_url,headers={"user-agent": user_agent})
        lyric_time = lyric_r.json()['lrc']['lyric']
        data['lyric'].append(re.sub(r'(\[.*?\])', '', lyric_time))
        song_url = 'https://music.163.com/song?id='+song_id
        song_r = requests.get(song_url,headers={"user-agent": user_agent})
        song_soup = BeautifulSoup(song_r.text, 'lxml')
        data['image'].append(song_soup.find("meta",property='og:image')['content'])
        data['url'].append(song_url)
        comment_url = 'https://music.163.com/api/v1/resource/comments/R_SO_4_'+song_id+'?limit=20&offset=0'
        comment_r = requests.get(comment_url,headers={"user-agent": user_agent})
        data['comment'].append(comment_r.json()['total'])
        time.sleep(random.uniform(1, 2))
        print(song_id,song_name)
df = pd.DataFrame(data)
df.to_csv("song_info.csv",index=False)