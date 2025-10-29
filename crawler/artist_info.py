import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

params = {'id': 1002, 'initial': 74}
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
r = requests.get('http://music.163.com/discover/artist/cat', params=params, headers={"user-agent": user_agent})
soup = BeautifulSoup(r.text, 'lxml')
artists = list(soup.find_all('a', attrs={'class': 'nm nm-icn f-thide s-fc0'}))
data = {
    'id': [],
    'name': [],
    'image': [],
    'description': [],
    'url': []
}
for artist in artists:
    artist_id = artist['href'].replace('/artist?id=', '').strip()
    data['id'].append(artist_id)
    artist_name = artist['title'].replace('的音乐', '')
    data['name'].append(artist_name)
    artist_url = "https://music.163.com/artist?id="+artist_id
    artist_r = requests.get(artist_url,headers={"user-agent": user_agent})
    artist_soup = BeautifulSoup(artist_r.text, 'lxml')
    data['image'].append(artist_soup.find("meta",property='og:image')['content'])
    data['description'].append(artist_soup.find("meta",property='og:abstract')['content'].replace('\n',' '))
    data['url'].append(artist_url)
    time.sleep(random.uniform(1, 2))
    print(artist_id,artist_name)
df = pd.DataFrame(data)
df.to_csv("artist_info.csv",index=False)