"""
=============================================================================
SECTOR: MODELOS DE EMBEDDINGS Y ALMACENAMIENTO VECTORIAL (FAISS)
=============================================================================
En este archivo se gestiona la conversión de texto a vectores numéricos (Embeddings)
y su indexación en memoria/disco con FAISS (Facebook AI Similarity Search),
el estándar de la industria para RAG (Retrieval-Augmented Generation).
=============================================================================
"""

import os
from pathlib import Path
from typing import List, Optional
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_ollama import OllamaEmbeddings
from langchain_openai import OpenAIEmbeddings

from .config import VECTOR_STORE_DIR, LLM_PROVIDER, OLLAMA_BASE_URL, OLLAMA_EMBED_MODEL, OPENAI_API_KEY
from .document_loader import load_all_documents, split_documents

FAISS_INDEX_DIR = Path(VECTOR_STORE_DIR).parent / "faiss_index"

# ---------------------------------------------------------------------------
# BLOQUE 1: Selección e Instanciación del Modelo de Embeddings
# En este bloque se determina cuál modelo se encargará de transformar los fragmentos
# de texto en vectores numéricos de alta dimensión (Ollama nomic-embed-text o HuggingFace).
# ---------------------------------------------------------------------------
def get_embeddings_model(provider: str = None):
    selected_provider = (provider or LLM_PROVIDER).lower()
    
    if selected_provider == "ollama":
        try:
            return OllamaEmbeddings(
                base_url=OLLAMA_BASE_URL,
                model=OLLAMA_EMBED_MODEL
            )
        except Exception as e:
            print(f"[WARN] No se pudo conectar a Ollama Embeddings ({e}). Usando HuggingFace de respaldo...")
            return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
            
    elif selected_provider == "openai" and OPENAI_API_KEY:
        return OpenAIEmbeddings(api_key=OPENAI_API_KEY)
        
    else:
        return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# ---------------------------------------------------------------------------
# BLOQUE 2: Indexación y Persistencia del VectorStore FAISS (Advanced RAG)
# En este bloque se construye el índice vectorial en memoria con FAISS (Facebook AI Similarity Search),
# permitiendo búsqueda semántica por similitud de coseno rápida y persistencia local en disco.
# ---------------------------------------------------------------------------
def initialize_vector_store(documents: Optional[List[Document]] = None, provider: str = None) -> FAISS:
    embeddings = get_embeddings_model(provider)
    index_path = str(FAISS_INDEX_DIR)
    
    # Si se pasan documentos explícitos o el índice no existe en disco, se genera un nuevo índice FAISS
    if documents is not None:
        print(f"[INFO] Indexando {len(documents)} fragmentos en FAISS en {index_path}...")
        vector_store = FAISS.from_documents(documents, embeddings)
        vector_store.save_local(index_path)
        print("[SUCCESS] Índice FAISS creado y guardado en disco exitosamente.")
        return vector_store
        
    # Intentar cargar índice FAISS guardado previamente
    if os.path.exists(index_path) and os.path.exists(os.path.join(index_path, "index.faiss")):
        print(f"[INFO] Cargando índice FAISS existente desde {index_path}...")
        try:
            vector_store = FAISS.load_local(
                index_path,
                embeddings,
                allow_dangerous_deserialization=True
            )
            return vector_store
        except Exception as e:
            print(f"[WARN] Error cargando índice FAISS existente ({e}). Generando uno nuevo...")
            
    # Generación inicial por defecto si no existía el índice
    all_docs = load_all_documents()
    chunks = split_documents(all_docs)
    print(f"[INFO] Indexando {len(chunks)} fragmentos iniciales en FAISS...")
    vector_store = FAISS.from_documents(chunks, embeddings)
    vector_store.save_local(index_path)
    print("[SUCCESS] Índice FAISS inicial guardado en disco.")
    return vector_store
