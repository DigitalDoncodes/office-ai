import os
from typing import List
import httpx
import numpy as np
from sqlalchemy.orm import Session
from app.database.connection import SessionLocal
from app.database.models import DocumentEmbedding
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, TextLoader

class LocalRAGService:
    def __init__(self, docs_dir: str = "app/documents"):
        self.docs_dir = docs_dir
        self.ollama_url = "http://localhost:11434/api/embeddings"
        self.model_name = "nomic-embed-text"

    def _get_embedding(self, text: str) -> List[float]:
        try:
            with httpx.Client(timeout=30.0) as client:
                response = client.post(
                    self.ollama_url,
                    json={"model": self.model_name, "prompt": text}
                )
                response.raise_for_status()
                return response.json().get("embedding", [])
        except Exception as e:
            print(f"Embedding generation error: {e}")
            return []

    def ingest_documents(self) -> str:
        if not os.path.exists(self.docs_dir):
            os.makedirs(self.docs_dir, exist_ok=True)
            return "Documents directory created. Please add text files or PDFs to index."

        loaders = {
            ".pdf": PyPDFLoader,
            ".txt": TextLoader
        }
        
        raw_docs = []
        for root, _, files in os.walk(self.docs_dir):
            for file in files:
                file_path = os.path.join(root, file)
                ext = os.path.splitext(file)[1].lower()
                if ext in loaders:
                    try:
                        loader = loaders[ext](file_path)
                        loaded_pages = loader.load()
                        for page in loaded_pages:
                            raw_docs.append((page.page_content, file))
                    except Exception as e:
                        print(f"Error loading {file}: {e}")

        if not raw_docs:
            return "No documents found to ingest."

        text_splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=50)
        
        db: Session = SessionLocal()
        try:
            db.query(DocumentEmbedding).delete()
            
            total_chunks = 0
            for text, filename in raw_docs:
                chunks = text_splitter.split_text(text)
                for chunk in chunks:
                    vector = self._get_embedding(chunk)
                    if vector:
                        embedding_record = DocumentEmbedding(
                            content=chunk,
                            source_file=filename,
                        embedding=vector
                        )
                        db.add(embedding_record)
                        total_chunks += 1
            db.commit()
            return f"Successfully ingested and embedded {total_chunks} document chunks into PostgreSQL!"
        except Exception as e:
            db.rollback()
            return f"Ingestion failed: {e}"
        finally:
            db.close()

    def similarity_search(self, query: str, k: int = 3) -> List[str]:
        query_vector = self._get_embedding(query)
        if not query_vector:
            return []

        db: Session = SessionLocal()
        try:
            records = db.query(DocumentEmbedding).all()
            if not records:
                return []

            q_vec = np.array(query_vector)
            scored_docs = []
            
            for rec in records:
                doc_vec = np.array(rec.embedding)
                # Compute Cosine Similarity
                dot_product = np.dot(q_vec, doc_vec)
                norm_a = np.linalg.norm(q_vec)
                norm_b = np.linalg.norm(doc_vec)
                if norm_a > 0 and norm_b > 0:
                    similarity = dot_product / (norm_a * norm_b)
                else:
                    similarity = 0.0
                scored_docs.append((similarity, rec.content))

            # Sort by highest similarity score
            scored_docs.sort(key=lambda x: x[0], reverse=True)
            return [doc[1] for doc in scored_docs[:k]]
        except Exception as e:
            print(f"Similarity search error: {e}")
            return []