from sentence_transformers import SentenceTransformer
import numpy as np
import json
from pathlib import Path
from sentence_transformers import SentenceTransformer
from .search_utils import load_movies 


class SemanticSearch:
    def __init__(self):
        # Load embedding model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.embeddings = None
        self.documents = None
        self.document_map = {}
    
    def build_embeddings(self , documents):
        self.documents = documents
        self.document_map = {}

        for doc in documents:
            self.document_map[doc["id"]] = doc 
        
        movie_strings = [ f"{doc["title"]}: {doc['description']}" for doc in documents ]
        self.embeddings = self.model.encode(movie_strings , show_progress_bar = True)

        Path("cache").mkdir(exist_ok=True)
        np.save("cache/movie_embeddings.npy" , self.embeddings)

        return self.embeddings

    def search(self , query , limit = 1  ) :
        cache_file = Path("cache/movie_embeddings.npy")
        if not cache_file.exists():
            raise ValueError("No embeddings loaded. Call `load_or_create_embeddings` first.")

        if self.embeddings is None:
            raise ValueError("Generate embeddigns first")

        if not  self.documents:
            raise ValueError("not documents loaded")

        embedding = self.generate_embedding(query)

        lst = []

        for i ,  movie_embedding in enumerate(self.embeddings):
            score = cosine_similarity(embedding , movie_embedding)
            doc = self.documents[i]
            lst.append((score , doc) )
        
        lst.sort(key = lambda x : x[0] , reverse=True)
        top_results = lst[:limit]

        return [
            {
                "score" : score ,
                "title" : doc["title"] ,
                "description" : doc["description"]
            }
            for score , doc in top_results
        ]
    
    def load_or_create_embeddings(self , documents):
        self.documents = documents
        self.document_map = {}

        for doc in documents:
            self.document_map[doc["id"]] = doc 
        
        cache_file = Path("cache/movie_embeddings.npy")

        if cache_file.exists():
            self.embeddings = np.load(cache_file)

            if len(self.embeddings) == len(documents):
                return self.embeddings
        
        return self.build_embeddings(documents)
    
    def generate_embedding(self, text):
        
        if len(text) == 0 :
            raise ValueError("intput cannot be empty")
        
        if text is None or text.strip() == "":
            raise ValueError("input text canot be emptyspaces")
        
        embedding = self.model.encode([text])
        return embedding[0]


def cosine_similarity(vec1, vec2):
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return dot_product / (norm1 * norm2)

def embed_query_text(query: str):
    search = SemanticSearch()
    embedding = search.generate_embedding(query)

    print(f"Query: {query}")
    print(f"First 5 dimensions: {embedding[:5]}")
    print(f"Shape: {embedding.shape}")

def verify_embeddings():
    search = SemanticSearch()
    documents = load_movies()
    embeddings = search.load_or_create_embeddings(documents)

    print(f"len of embeddings : {embeddings.shape}")
    print(f"Number of docs:   {len(documents)}")
    print(f"Embeddings shape: {embeddings.shape[0]} vectors in {embeddings.shape[1]} dimensions")


def embed_text(text : str) :
    search = SemanticSearch()
    embedding = search.generate_embedding(text)

    print(f"Text: {text}")
    print(f"First 3 dimensions: {embedding[:3]}")
    print(f"Dimensions: {embedding.shape}")