import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('song_info.csv')
cluster_counts = df['cluster'].value_counts().sort_index()
plt.figure(figsize=(12, 12))
plt.pie(cluster_counts, labels=cluster_counts.index, autopct= lambda p : '{:.0f}'.format(p * sum(cluster_counts) / 100), startangle=140, pctdistance=0.95)
plt.title('Distribution of Songs by Name Cluster')
plt.savefig('pie_chart.jpg', bbox_inches='tight')
plt.show()