import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('song_info.csv')
top_artists = df['artist'].value_counts().head(50).index.tolist()
artist_cluster_distribution = df.groupby(['artist', 'cluster']).size().unstack().fillna(0)
artist_cluster_heatmap = artist_cluster_distribution.loc[top_artists]
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.figure(figsize=(12, 12))
sns.heatmap(artist_cluster_heatmap, cmap='OrRd', linewidths=.5, annot=False)
plt.title('Heatmap of Artists and Clusters')
plt.ylabel('Artists')
plt.xlabel('Clusters')
plt.savefig('heat_map.jpg', bbox_inches='tight')
plt.show()
