import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_csv('song_info.csv')
sns.set_theme(style="whitegrid")
cluster_mean_comment = df.groupby('cluster')['comment'].mean().reset_index().sort_values(by='cluster')
plt.figure(figsize=(12, 12))
sns.barplot(x='cluster', y='comment', data=cluster_mean_comment)
plt.title('Average Number of Comments per Cluster')
plt.xlabel('Cluster')
plt.ylabel('Average Number of Comments')
plt.savefig('bar_chart.jpg', bbox_inches='tight')
plt.show()