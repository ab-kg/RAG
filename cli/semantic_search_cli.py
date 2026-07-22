#!/usr/bin/env python3

from lib.semantic_search import embed_text ,  verify_embeddings , embed_query_text , SemanticSearch 
from lib.search_utils import load_movies 
import argparse 
import re  


def chunk_text(text , chunk_size=200 , overlap =0 ):
    words = text.split()
    chunks = []

    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    i = 0 
    step = chunk_size - overlap 

    while i < len(words):
        chunk = words[i: i + chunk_size]
        chunks.append(" ".join(chunk))
        i += step

    return chunks 

def  semantic_chunk_text(text , max_chunk_size=4 , overlap = 0 ):
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    chunks : list[str] = []

    if max_chunk_size <= 0:
        return []

    if overlap >= max_chunk_size:
        raise ValueError("overlap must be smaller than max_chunk_size")

    i = 0 
    step = max_chunk_size - overlap 

    while i < len(sentences): 
        chunk_sentences = sentences[i:i + max_chunk_size]
        chunk = " ".join(chunk_sentences)
        chunks.append(chunk)
        i += step
    return chunks 

def main():
    parser = argparse.ArgumentParser(description="Semantic Search CLI")

    subparsers = parser.add_subparsers(dest="command" , help="Available Commands")
    modelinfo = subparsers.add_parser("verify" , help="Verify embedded model is working")

    embedtext = subparsers.add_parser("embedquery" , help="Embed the text")
    embedtext.add_argument("text" , type=str , help="embed this text print the vector")

    search = subparsers.add_parser("search" , help="Embed the text")
    search.add_argument("query" , type=str ,nargs="+",  help="query the term semantically in the dataset")
    search.add_argument("limit" , type=int , nargs='?', default=5 , help="the limit for the query results")

    chunk = subparsers.add_parser("chunk" , help="Split text into chunks")
    chunk.add_argument("text" , type=str , help="text to chunk")
    chunk.add_argument("--chunk-size" , type=int , default=200 , help="size of each chunk")
    chunk.add_argument("--overlap" , type=int , default=0 , help="overlap  between chunks" )

    semantic_chunk = subparsers.add_parser("semantic_chunk" , help="Chunk text based on sentences ")
    semantic_chunk.add_argument("text" , type=str , help="text to chunk")
    semantic_chunk.add_argument("--max-chunk-size" , type=int , default=4 , help="max sentences per chunk")
    semantic_chunk.add_argument("--overlap" , type=int ,  default=0 , help="overlap in sentences" )

    embeddings = subparsers.add_parser("verify_embeddings" , help="Embed the text")
    args = parser.parse_args()

    match args.command:
        case "search":
            print("searching the query semantically")
            srch = SemanticSearch()
            movies = load_movies()
            srch.load_or_create_embeddings(movies)
            lst = srch.search(args.query , args.limit )
            for item in lst:
                print(item['score'])
                print(item['title'])
        
        case "semantic_chunk":
            texts = args.text
            size = args.max_chunk_size
            overlap = args.overlap 
            chunks = semantic_chunk_text(texts , size , overlap )
            print(f"Semantically Chunking {len(texts)} characters " )
            
            for i , ch in enumerate(chunks , 1):
                print(f"{i}. {ch}")
    
        case "chunk":
            text = args.text
            size = args.chunk_size 
            overlap = args.overlap 

            chunks = chunk_text(text , size , overlap )
            print(f"Chunking {len(text)} characters " )

            for i , ch in enumerate(chunks , 1):
                print(f"{i}. {ch}")
    
        case "embedquery":
            print("embedding the input query")
            embed_query_text(args.text)
        
        case "verify_embeddings":
            print("creating embeddings for movies dataset")
            verify_embeddings()

        case _:
            parser.print_help()

if __name__ == "__main__":
    main()