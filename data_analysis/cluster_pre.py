import os
os.environ['OMP_NUM_THREADS'] = '2'
from sentence_transformers import SentenceTransformer
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = pd.read_csv('song_info.csv')
model = SentenceTransformer('D:\\workingfiles\\python\\program1\\jina-embeddings-v2-base-zh',trust_remote_code=True)
name_embeddings = model.encode(data['name'].tolist())
wcss = []
for i in range(1, 500):
    kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42)
    kmeans.fit(name_embeddings)
    wcss.append(kmeans.inertia_)
    print(f'{i} clusters finished')
plt.figure(figsize=(15,6))
plt.plot(range(1, 500), wcss, marker='o', linestyle='--')
plt.title('Elbow Method')
plt.xlabel('Number of Clusters')
plt.ylabel('WCSS')
plt.grid(True)
plt.savefig('elbow_method.jpg', bbox_inches='tight')
plt.show()