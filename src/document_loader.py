"""
=============================================================================
SECTOR: CARGA DE DOCUMENTOS, TOKENIZACIÓN Y SEGMENTACIÓN (CHUNKING)
=============================================================================
En este archivo se implementan las funciones necesarias para cargar archivos en
formatos Markdown (.md), PDF (.pdf) y CSV (.csv) desde la carpeta de documentación,
y posteriormente realizar el proceso de tokenización y segmentación (chunking) en
bloques de texto optimizados para el modelo vectorial.
=============================================================================
"""

import os
from pathlib import Path
from typing import List
from langchain_core.documents import Document
from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader,
    CSVLoader,
    UnstructuredMarkdownLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from .config import DOCS_DIR, CHUNK_SIZE, CHUNK_OVERLAP

# ---------------------------------------------------------------------------
# BLOQUE 1: Ingesta y Lectura Multi-Formato de Documentos
# En este bloque se recorren los archivos de la base de conocimiento y se invocan
# los cargadores correspondientes (TextLoader, PyPDFLoader, CSVLoader), asociando
# el nombre del archivo de origen en los metadatos de cada objeto Document.
# ---------------------------------------------------------------------------
def load_all_documents(docs_path: str = None) -> List[Document]:
    target_dir = Path(docs_path or DOCS_DIR)
    documents = []
    
    if not target_dir.exists():
        print(f"[WARN] El directorio {target_dir} no existe.")
        return documents

    for file_path in target_dir.glob("*"):
        ext = file_path.suffix.lower()
        try:
            if ext in [".md", ".txt"]:
                loader = TextLoader(str(file_path), encoding="utf-8")
                docs = loader.load()
                for d in docs:
                    d.metadata["source_name"] = file_path.name
                documents.extend(docs)
            elif ext == ".pdf":
                loader = PyPDFLoader(str(file_path))
                docs = loader.load()
                for d in docs:
                    d.metadata["source_name"] = file_path.name
                documents.extend(docs)
            elif ext == ".csv":
                loader = CSVLoader(str(file_path), encoding="utf-8")
                docs = loader.load()
                for d in docs:
                    d.metadata["source_name"] = file_path.name
                documents.extend(docs)
        except Exception as e:
            print(f"[ERROR] No se pudo cargar el archivo {file_path.name}: {e}")

    print(f"[INFO] Se cargaron exitosamente {len(documents)} documentos/filas desde {target_dir}")
    return documents

# ---------------------------------------------------------------------------
# BLOQUE 2: Tokenización y Segmentación en Fragmentos (Chunking)
# En este bloque se utiliza RecursiveCharacterTextSplitter para dividir los textos
# en bloques respetando los encabezados (##, ###) y párrafos, aplicando las reglas
# de tamaño máximo (chunk_size) y superposición de caracteres (chunk_overlap).
# ---------------------------------------------------------------------------
def split_documents(documents: List[Document], chunk_size: int = None, chunk_overlap: int = None) -> List[Document]:
    c_size = chunk_size or CHUNK_SIZE
    c_overlap = chunk_overlap or CHUNK_OVERLAP
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=c_size,
        chunk_overlap=c_overlap,
        separators=["\n## ", "\n### ", "\n\n", "\n", " ", ""]
    )
    
    chunks = text_splitter.split_documents(documents)
    print(f"[INFO] Chunking completado: {len(chunks)} fragmentos generados (Size={c_size}, Overlap={c_overlap}).")
    return chunks
