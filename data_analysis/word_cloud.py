from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt
from collections import Counter
import jieba
import pandas as pd

df = pd.read_csv('song_info.csv')
word_list = jieba.lcut('\n'.join(df['lyric'].astype(str)))
with open('stopwords_full.txt', 'r', encoding='utf-8') as file:
    stopwords = set([line.strip() for line in file.readlines()])
stopwords.update(['music','studio','nan','作词','作曲','编曲','演唱','翻唱','制作','混音','音乐','统筹','工作室','监制','出品','录音','吉他','后期','策划','编写','母带','词','曲','男','女','合'])
filtered_words = [word for word in word_list if word.lower() not in stopwords and word.isalpha()]
word_freq = Counter(filtered_words)
top_words = word_freq.most_common(20)
total_words = sum(word_freq.values())
top_words_with_percentage = [(word, count, count / total_words * 100) for word, count in top_words]
for word, count, percentage in top_words_with_percentage:
    print(f"word: {word}, count: {count}, percentage: {percentage:.2f}%")
wordcloud = WordCloud(width=800, height=400, background_color='white', font_path='C:\\Windows\\Fonts\\simsun').generate_from_frequencies(word_freq)
plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.savefig('word_cloud.jpg', bbox_inches='tight')
plt.show()