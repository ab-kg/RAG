#!usr/bin/env python3

import argparse
from lib.keyword_search import search_command , build_command , tf_command ,idf_command , tfidf_command ,bm25_idf_command , BM25_K1 ,bm25_tf_command ,BM25_B ,bm25search_command


def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command" , help="Available commands" )

    subparsers.add_parser("build", help="Build the inverted index")


    search_parser = subparsers.add_parser("search" , help="Search movies using BM25") 
    search_parser.add_argument("query" , type=str , help="Search query" ) 


    tf_parser = subparsers.add_parser("tf" , help="Get the term frequency of the movie")
    tf_parser.add_argument("doc_id" , type=int , help="Doc id is tells which movie we want")
    tf_parser.add_argument("term" , type=str , help="we need to find the frequency of this term int that MOVIE description ")


    idf_parser = subparsers.add_parser( "idf", help="Get inverse document frequency for a given term")
    idf_parser.add_argument("term", type=str, help="Term to get IDF for")


    tfidf_parser = subparsers.add_parser("tfidf" , help="Get the TFIDF for the token")
    tfidf_parser.add_argument("doc_id" , type=int , help="Doc id is tells which movie we want to look into")
    tfidf_parser.add_argument("term" , type=str , help="Get the TF-IDF for the token")


    bm25_idf_parser = subparsers.add_parser("bm25idf", help="Get BM25 IDF score for a given term")
    bm25_idf_parser.add_argument("term", type=str, help="Term to get BM25 IDF score for")

    bm25_tf_parser = subparsers.add_parser(
    "bm25tf", help="Get BM25 TF score for a given document ID and term"
    )
    bm25_tf_parser.add_argument("doc_id", type=int, help="Document ID")
    bm25_tf_parser.add_argument("term", type=str, help="Term to get BM25 TF score for")
    bm25_tf_parser.add_argument("k1", type=float, nargs='?', default=BM25_K1, help="Tunable BM25 K1 parameter")
    bm25_tf_parser.add_argument("b", type=float, nargs='?', default=BM25_B, help="Tunable BM25 b parameter")


    bm25search_parser = subparsers.add_parser("bm25search", help="Search movies using full BM25 scoring")
    bm25search_parser.add_argument("query", type=str, help="Search query")



    args = parser.parse_args()
    match args.command:
        case "build":
            print("Building inverted index")
            build_command()
            print("Inverted index built successfully")

        case "search":
            print("Searching for: " , args.query ) 
            results = search_command(args.query)
            for i , res in enumerate(results , 1):
                print(f"{i}. ({res['id']}) {res['title']}")
        
        case "tf":
            tf = tf_command(args.doc_id, args.term)
            print(f"Term frequency of '{args.term}' in document '{args.doc_id}': {tf}")
        
        case "idf":
            idf = idf_command(args.term)
            print(f"Inverse document frequency of '{args.term}': {idf:.2f}")
        
        case "tfidf":
            tfidf = tfidf_command(args.doc_id , args.term)
            print(f"TFIDF of '{args.doc_id}' , '{args.term}': {tfidf:.2f} ")
        
        case "bm25idf":
            bm25idf = bm25_idf_command(args.term)
            print(f"BM25 IDF score of '{args.term}': {bm25idf:.2f}")
        
        case "bm25tf":
            bm25tf = bm25_tf_command(args.doc_id , args.term, args.k1 , args.b)
            print(f"BM25 TF score of '{args.term}' in document '{args.doc_id}': {bm25tf:.2f}")
        
        case "bm25search":
            print("Searching for:", args.query)
            results = bm25search_command(args.query)
            for i, res in enumerate(results, 1):
                print(f"{i}. ({res['id']}) {res['title']} - Score: {res['score']:.2f}")

        case _:
            parser.print_help()

if __name__ == "__main__":
    main()