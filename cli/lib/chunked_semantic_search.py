import os
import json
import numpy as np

from semantic_search import SemanticSearch
from semantic_search_cli import semantic_chunk_text

class ChunkedSemanticSearch(SemanticSearch):

    def __init__(self , model_name : str="all-MiniLM-L6-v2")-> None:
        super().__init__(model_name)
        self.chunk_embeddings = None
        self.chunk_metadata = None 

    def build_chunk_embeddings(self , documents : list[dict]) -> np.ndarray:
        self.documents = documents 

        self.document_map = {
            doc['title'] : idx for idx , doc in enumerate(documents)
        }

        all_chunks = []
        chunk_metadata = []

        for movie_idx , doc in enumerate(documents):
            description = doc.get("description", "").strip()
            if not description:
                continue 

            chunks = semantic_chunk_text(description , max_chunk_size=4 , overlap =1)
            total_chunks = len(chunks)

            for chunk_idx , chunk in enumerate(chunks):
                all_chunks.append(chunk)

                chunk_metadata.append({
                    "movie_idx": movie_idx,
                    "chunk_idx": chunk_idx,
                    "total_chunks": total_chunks
                })
        
        embeddings = self.model.encode(all_chunks)
        
        self.chunk_embeddings = embeddings 
        self.chunk_metadata = chunk_metadata 

        os.makedirs("cache", exist_ok=True)
        np.save("cache/chunk_embeddings.npy" , embeddings)

        with open("cache/chunk_metadata.json", "w") as f:
            json.dump(
                {
                    "chunks": chunk_metadata ,
                    "total_chunks": len(all_chunks)
                },
                f,
                indent=2
            )
        return embeddings 