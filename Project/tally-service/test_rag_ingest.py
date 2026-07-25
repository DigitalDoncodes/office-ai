from app.services.rag_service import LocalRAGService

if __name__ == "__main__":
    rag = LocalRAGService()
    
    print("1. Ingesting documents into local vector store...")
    ingest_result = rag.ingest_documents()
    print(ingest_result)
    
    print("\n2. Performing similarity search for 'loan approval'...")
    results = rag.similarity_search("What are the loan approval rules?")
    for idx, doc in enumerate(results, 1):
        print(f"\nResult {idx}:\n{doc}")