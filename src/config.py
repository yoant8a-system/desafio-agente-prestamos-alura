"""
=============================================================================
CONFIGURACIÓN GLOBAL Y VARIABLES DE ENTORNO
=============================================================================
En este archivo se centralizan y leen las variables de entorno desde el archivo
.env, se definen los parámetros del pipeline RAG (tamaño de bloque y solapamiento)
y se establecen los proveedores de LLM y sus credenciales de API.
=============================================================================
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# BLOQUE 1: Carga de Variables de Entorno y Rutas del Sistema
# En este bloque se determina la ruta raíz del proyecto y se leen las variables
# configuradas en el archivo .env utilizando python-dotenv.
# ---------------------------------------------------------------------------
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

BASE_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = os.getenv("DOCS_DIR", str(BASE_DIR / "docs"))
VECTOR_STORE_DIR = os.getenv("VECTOR_STORE_DIR", str(BASE_DIR / "chroma_db"))

# ---------------------------------------------------------------------------
# BLOQUE 2: Parámetros de Tokenización, Chunking y Segmentación
# En este bloque se configuran las constantes de tamaño de fragmento (CHUNK_SIZE)
# y la superposición (CHUNK_OVERLAP) para la división de documentos.
# ---------------------------------------------------------------------------
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 800))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 150))

# ---------------------------------------------------------------------------
# BLOQUE 3: Configuración de Servidor Local y Modelos Ollama
# En este bloque se establecen la dirección base y los modelos de lenguaje y
# embeddings para el entorno local con Ollama.
# ---------------------------------------------------------------------------
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama").lower()
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
OLLAMA_EMBED_MODEL = os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text")

# ---------------------------------------------------------------------------
# BLOQUE 4: Credenciales de API y Proveedores en la Nube
# En este bloque se leen las llaves de acceso y se asignan los modelos por
# defecto para OpenAI, Groq y Google Gemini.
# ---------------------------------------------------------------------------
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-lite")
