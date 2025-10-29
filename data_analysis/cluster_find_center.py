from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
import numpy as np
import pandas as pd

df = pd.read_csv('song_info.csv')
sorted_df = df.sort_values(by='cluster')
grouped_names = sorted_df.groupby('cluster')['name'].apply(list)
model = SentenceTransformer('D:\\workingfiles\\python\\program1\\jina-embeddings-v2-base-zh',trust_remote_code=True)

def find_center(names):
    name_embeddings = model.encode(names)
    centroid = np.mean(name_embeddings, axis=0)
    similarity = cosine_similarity([centroid], name_embeddings)
    most_similar_index = np.argmax(similarity)
    return names[most_similar_index]

central_name = [(cluster, find_center(names)) for cluster, names in grouped_names.items()]
central_name_df = pd.DataFrame(central_name, columns=['cluster', 'central_name'])
central_name_df.to_csv('cluster_center.csv',index=False)