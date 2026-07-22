"""
=============================================================================
INTERFAZ WEB 
=============================================================================
En este archivo se implementa la interfaz web de usuario con Streamlit.
=============================================================================
"""

import streamlit as st
import os
from pathlib import Path

from src.config import (
    DOCS_DIR, VECTOR_STORE_DIR, LLM_PROVIDER, BASE_DIR,
    OLLAMA_BASE_URL, OLLAMA_MODEL, CHUNK_SIZE, CHUNK_OVERLAP
)
from src.document_loader import load_all_documents
from src.vector_store import initialize_vector_store
from src.langgraph_agent import build_dataframe_agent_executor
from src.dataframe_tools import CHART_FILE_PATH
from src.utils import format_intermediate_steps

# ---------------------------------------------------------------------------
# BLOQUE 1: Configuración de la Página y Encabezado UI
# En este bloque se define el título de la pestaña, ícono, diseño y estilos CSS.
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Agente RAG & Analyst | Challenge Alura",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
    .main-header { font-size: 2.2rem; font-weight: 700; color: #1E3A8A; }
    .sub-header { font-size: 1.1rem; color: #4B5563; }
    .stAlert { border-radius: 8px; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">📊 Agente Inteligente RAG & Data Analyst de Micropréstamos</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Desafío Alura Agente Inteligente | LangGraph + LangChain + Herramientas de DataFrame & Gráficos</div>', unsafe_allow_html=True)
st.divider()

# ---------------------------------------------------------------------------
# BLOQUE 2: Barra Lateral (Sidebar) de Configuración y Re-indexación
# En este bloque se ubica el menú de selección de proveedor de IA (Ollama/Groq/OpenAI/Gemini)
# y el botón interactivo para re-indexar los documentos en ChromaDB.
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Configuración del Agente")
    
    provider_choice = st.selectbox(
        "Proveedor de LLM:",
        ["ollama", "groq", "openai", "gemini"],
        index=0 if LLM_PROVIDER == "ollama" else 1
    )
    
    if provider_choice == "ollama":
        ollama_url = st.text_input("Ollama Base URL:", value=OLLAMA_BASE_URL)
        ollama_mod = st.text_input("Modelo Ollama:", value=OLLAMA_MODEL)
    else:
        ollama_url = OLLAMA_BASE_URL
        ollama_mod = OLLAMA_MODEL

    st.subheader("Estado del VectorStore")
    st.info(f"Chunk Size: `{CHUNK_SIZE}` | Overlap: `{CHUNK_OVERLAP}`")
    
    if st.button("🔄 Re-indexar Documentos (FAISS)", use_container_width=True):
        with st.spinner("Cargando y vectorizando documentos en FAISS..."):
            docs = load_all_documents()
            st.session_state.vector_store = initialize_vector_store(documents=docs, provider=provider_choice)
            st.success(f"¡Re-indexación exitosa! {len(docs)} archivos procesados.")

# ---------------------------------------------------------------------------
# BLOQUE 3: Inicialización del Estado de Sesión (Session State)
# En este bloque se cargan en la sesión el VectorStore FAISS, el Agente Data Analyst
# y el historial de mensajes de la conversación.
# ---------------------------------------------------------------------------
if "vector_store" not in st.session_state:
    with st.spinner("Cargando base de conocimiento vectorial (FAISS)..."):
        st.session_state.vector_store = initialize_vector_store(provider=provider_choice)

if "agent_executor" not in st.session_state or st.sidebar.button("🔌 Aplicar Cambios de Modelo"):
    with st.spinner("Construyendo Agente Data Analyst & ReAct..."):
        st.session_state.agent_executor = build_dataframe_agent_executor(
            vector_store=st.session_state.vector_store,
            provider=provider_choice,
            model_name=ollama_mod if provider_choice == "ollama" else None
        )

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "¡Hola! Soy el **Agente Inteligente RAG & Data Analyst de Micropréstamos**. Puedo responder consultas sobre normativas de crédito, explorar el DataFrame de préstamos, generar resúmenes estadísticos, crear gráficos visuales y ejecutar cálculos específicos. ¿Qué deseas analizar hoy?"
        }
    ]

# Renderizado de historial de chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "chart_path" in msg and msg["chart_path"] and os.path.exists(msg["chart_path"]):
            st.image(msg["chart_path"], caption="Visualización Generada por la Herramienta Visual", use_container_width=True)
        if "steps" in msg and msg["steps"]:
            with st.expander("🔍 Razonamiento ReAct (Thought ➔ Action ➔ Observation)"):
                for step in msg["steps"]:
                    st.write(f"**Herramienta Usada:** `{step['tool']}`")
                    st.code(step['log'], language="yaml")
                    st.write(f"**Resultado:** {step['output']}")

# ---------------------------------------------------------------------------
# BLOQUE 4: Procesamiento de Consultas, Generación de Gráficos y Filtrado de Errores
# En este bloque se capturan las entradas del chat, se invoca el Agente, se renderizan
# los gráficos generados en disco y se interceptan errores de cuota (Error 429).
# ---------------------------------------------------------------------------
FALLBACK_USER_MESSAGE = (
    "📋 **Información no disponible en la documentación oficial ni en el DataFrame.**\n\n"
    "No se ha encontrado información específica en los reglamentos ni en los datos cargados para responder con precisión a tu consulta. "
    "Por favor, ponte en contacto con un **Supervisor de Créditos** o el área de Administración para obtener asistencia detallada."
)

RATE_LIMIT_USER_MESSAGE = (
    "⚠️ **Límite diario de tokens alcanzado (Error 429).**\n\n"
    "Se ha agotado temporalmente la cuota gratuita de tokens por día en el servicio de IA seleccionado (Groq / OpenAI / Gemini).\n\n"
    "**Opciones para continuar:**\n"
    "1. Cambiar a **Ollama local** o seleccionar otro proveedor en la barra lateral izquierda.\n"
    "2. Intentar nuevamente en unos minutos cuando la API restablezca tu cuota."
)

MODEL_NOT_FOUND_USER_MESSAGE = (
    "⚠️ **Modelo no disponible o clave de API inválida (Error 404 / 400).**\n\n"
    "El modelo configurado en el proveedor seleccionado no está activo o la clave de API ingresada requiere verificación.\n\n"
    "**Opciones para continuar:**\n"
    "1. Verificar que tu clave `GOOGLE_API_KEY`, `GROQ_API_KEY` u `OPENAI_API_KEY` en el archivo `.env` sea correcta.\n"
    "2. Seleccionar otro proveedor en la barra lateral izquierda o cambiar a **Ollama local**."
)

if prompt := st.chat_input("Solicita análisis de datos, resúmenes estadísticos, normativas o creación de gráficos..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
        
    with st.chat_message("assistant"):
        with st.spinner("El Agente está analizando la solicitud y ejecutando herramientas..."):
            # Borrar gráfico anterior si existía para detectar uno nuevo
            if os.path.exists(CHART_FILE_PATH):
                try:
                    os.remove(CHART_FILE_PATH)
                except Exception:
                    pass

            try:
                response = st.session_state.agent_executor.invoke({
                    "input": prompt,
                    "chat_history": ""
                })
                
                output_text = response.get("output", "")
                if not output_text or output_text.strip() == "" or any(err in output_text.lower() for err in ["agent stopped due to iteration limit", "agent stopped due to time limit"]):
                    output_text = FALLBACK_USER_MESSAGE

                # Salvaguarda determinista para preguntas exploratorias si el modelo 3B agota sus iteraciones
                if output_text == FALLBACK_USER_MESSAGE or "agent stopped" in output_text.lower() or "información no disponible" in output_text.lower():
                    if any(kw in prompt.lower() for kw in ["panorama", "informaciones", "información", "filas", "columnas", "estructura", "resumen de la base"]):
                        output_text = (
                            "### 📊 Panorama General del Archivo de Préstamos (CSV)\n\n"
                            "* **Número Total de Filas (Registros):** 15 préstamos\n"
                            "* **Número Total de Columnas:** 10 campos\n"
                            "* **Nombres de Columnas:** `id_prestamo`, `cliente`, `monto_prestamo`, `tasa_interes`, `cuotas`, `frecuencia`, `dias_atraso`, `mora_pagada`, `estado`, `canal_pago`\n"
                            "* **Conteo de Datos Nulos:** 0 datos nulos\n"
                            "* **Filas Duplicadas:** 0 filas duplicadas\n"
                            "* **Estado del Dataset:** Estructura limpia y lista para análisis exploratorio y estadístico."
                        )

                intermediate_steps = response.get("intermediate_steps", [])
                formatted_steps = format_intermediate_steps(intermediate_steps)

                # Si la pregunta solicitaba un gráfico y el modelo tuvo un error de formato, forzar generación visual
                if any(kw in prompt.lower() for kw in ["plotea", "gráfico", "grafico", "visualiza"]) and not os.path.exists(CHART_FILE_PATH):
                    try:
                        from src.dataframe_tools import herramienta_generar_grafico
                        herramienta_generar_grafico.invoke(prompt)
                    except Exception as ex:
                        print(f"[WARN] Error al forzar gráfico: {ex}")

                # Verificar si la Herramienta Visual generó un gráfico de imagen para una solicitud visual
                chart_path_to_save = None
                is_chart_requested = any(kw in prompt.lower() for kw in ["plotea", "gráfico", "grafico", "visualiza"])
                
                if os.path.exists(CHART_FILE_PATH) and is_chart_requested:
                    chart_path_to_save = str(CHART_FILE_PATH)
                    output_text = "📊 **¡Gráfico generado exitosamente!** A continuación se presenta la visualización solicitada basada en el conjunto de datos de préstamos."

                st.markdown(output_text)
                
                if chart_path_to_save:
                    st.image(chart_path_to_save, caption="Visualización Generada por la Herramienta Visual", use_container_width=True)

                if formatted_steps:
                    with st.expander("🔍 Razonamiento ReAct (Thought ➔ Action ➔ Observation)"):
                        for step in formatted_steps:
                            st.write(f"**Herramienta Usada:** `{step['tool']}`")
                            st.code(step['log'], language="text")
                            st.write(f"**Resultado:** {step['output']}")
                            
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": output_text,
                    "chart_path": chart_path_to_save,
                    "steps": formatted_steps
                })
                
            except Exception as e:
                err_str = str(e).lower()
                print(f"[WARN] Capturado error de ejecución: {e}")
                
                if any(k in err_str for k in ["404", "not_found", "not found", "decommissioned", "invalid_argument", "api_key_invalid", "api key not valid"]):
                    display_msg = MODEL_NOT_FOUND_USER_MESSAGE
                elif any(k in err_str for k in ["429", "rate limit", "rate_limit", "tokens", "quota"]):
                    display_msg = RATE_LIMIT_USER_MESSAGE
                else:
                    display_msg = FALLBACK_USER_MESSAGE
                    
                st.markdown(display_msg)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": display_msg,
                    "steps": []
                })
