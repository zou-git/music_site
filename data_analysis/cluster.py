import os
os.environ['OMP_NUM_THREADS'] = '2'
from sentence_transformers import SentenceTransformer
import pandas as pd
from sklearn.cluster import KMeans

data = pd.read_csv('song_info.csv')
model = SentenceTransformer('D:\\workingfiles\\python\\program1\\jina-embeddings-v2-base-zh',trust_remote_code=True)
name_embeddings = model.encode(data['name'].tolist())
kmeans = KMeans(n_clusters=50, init='k-means++', random_state=42)
data['cluster'] = kmeans.fit_predict(name_embeddings)
data.to_csv('song_info.csv',index=False)