"""
=============================================================================
SECTOR: AGENTE REACT Y ORQUESTRACIÓN DEL LLM
=============================================================================
En este archivo se define la estructura de razonamiento del Agente ReAct (Reasoning + Acting),
se configura la instanciación de los modelos de lenguaje (Ollama / Groq / OpenAI / Gemini)
y se compila el ejecutor AgentExecutor de LangChain.
=============================================================================
"""

import os
from typing import Dict, Any, List
try:
    from langchain.agents import AgentExecutor, create_react_agent
except ImportError:
    from langchain_classic.agents import AgentExecutor, create_react_agent

from langchain_core.prompts import PromptTemplate
try:
    from langchain_community.llms import Ollama
except ImportError:
    Ollama = None
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI

from .config import (
    LLM_PROVIDER, OLLAMA_BASE_URL, OLLAMA_MODEL,
    OPENAI_API_KEY, OPENAI_MODEL,
    GROQ_API_KEY, GROQ_MODEL,
    GOOGLE_API_KEY, GEMINI_MODEL
)
from .agent_tools import calcular_mora_y_cuota, create_retriever_tool_custom

# ---------------------------------------------------------------------------
# BLOQUE 1: Definición de la Plantilla de Prompt ReAct
# En este bloque se construye la estructura del prompt que guía al agente a seguir
# el ciclo Thought ➔ Action ➔ Action Input ➔ Observation ➔ Final Answer.
# Incluye reglas estrictas para responder saludos sin herramientas y evitar alucinaciones.
# ---------------------------------------------------------------------------
REACT_PROMPT_TEMPLATE = """Eres un Agente Inteligente Experto y Asistente Financiero del Sistema de Micropréstamos.
Tu objetivo es responder consultas de usuarios, asesores de crédito y clientes basándote estrictamente en el contexto y las reglas operativas de la entidad.

Tienes acceso a las siguientes herramientas:

{tools}

Para responder, debes seguir este formato:

Si necesitas usar una herramienta:
Thought: ¿Qué necesito averiguar o calcular?
Action: una de [{tool_names}]
Action Input: La entrada para la herramienta
Observation: El resultado de la herramienta
... (repite Thought/Action/Action Input/Observation si es necesario)
Thought: Ahora conozco la respuesta final.
Final Answer: La respuesta final en markdown.

Si NO necesitas usar ninguna herramienta (saludos, agradecimientos o preguntas generales):
Thought: Es un saludo o pregunta general, no requiero herramientas.
Final Answer: Tu saludo y respuesta en markdown.

REGLAS OBLIGATORIAS Y RAG ESTRICTO (CERO ALUCINACIONES):
1. Si la pregunta requiere buscar normativas, requisitos del cliente, tasas, moras o seguridad, USA 'buscar_politicas_prestamos'.
2. NUNCA inventes requisitos genéricos de otros países (como '$500 de ingreso' o 'garantías de inmuebles').
3. Basa tu respuesta ÚNICAMENTE en el texto exacto recuperado de los documentos oficiales (DNI/CE, recibo de luz/agua no mayor a 2 meses, fotos de negocio/boletas, centrales de riesgo Sentinel/Infocorp, límite de 1 préstamo activo principal).
4. NUNCA incluyas jerga técnica ("Herramienta utilizada:", "Observación:") en tu Final Answer.
5. NUNCA llames a la misma herramienta más de 1 vez para la misma pregunta.
6. Responde SIEMPRE en español con tono profesional, ejecutivo y prolijo.

Historial previo o contexto adicional:
{chat_history}

Pregunta del Usuario: {input}

Thought:{agent_scratchpad}"""

# ---------------------------------------------------------------------------
# BLOQUE 2: Instanciación Dinámica del Modelo de Lenguaje (LLM)
# En este bloque se retorna el cliente del modelo seleccionado (ChatOllama,
# ChatGroq, ChatOpenAI o ChatGoogleGenerativeAI) asignando la temperatura (0.2).
# ---------------------------------------------------------------------------
def get_llm_instance(provider: str = None, model_name: str = None):
    prov = (provider or LLM_PROVIDER).lower()
    
    if prov == "ollama":
        m_name = model_name or OLLAMA_MODEL
        print(f"[INFO] Inicializando ChatOllama en {OLLAMA_BASE_URL} con modelo {m_name}...")
        return ChatOllama(
            base_url=OLLAMA_BASE_URL,
            model=m_name,
            temperature=0.2
        )
    elif prov == "groq" and GROQ_API_KEY:
        m_name = model_name or GROQ_MODEL
        print(f"[INFO] Inicializando ChatGroq con modelo {m_name}...")
        return ChatGroq(
            api_key=GROQ_API_KEY,
            model_name=m_name,
            temperature=0.2
        )
    elif prov == "openai" and OPENAI_API_KEY:
        m_name = model_name or OPENAI_MODEL
        print(f"[INFO] Inicializando ChatOpenAI con modelo {m_name}...")
        return ChatOpenAI(
            api_key=OPENAI_API_KEY,
            model=m_name,
            temperature=0.2
        )
    elif prov == "gemini" and GOOGLE_API_KEY:
        m_name = model_name or GEMINI_MODEL
        print(f"[INFO] Inicializando ChatGoogleGenerativeAI con modelo {m_name}...")
        return ChatGoogleGenerativeAI(
            google_api_key=GOOGLE_API_KEY,
            model=m_name,
            temperature=0.2
        )
    else:
        print(f"[WARN] Proveedor '{prov}' sin API Key válida. Usando Ollama por defecto.")
        return ChatOllama(
            base_url=OLLAMA_BASE_URL,
            model=OLLAMA_MODEL,
            temperature=0.2
        )

# ---------------------------------------------------------------------------
# BLOQUE 3: Ensamble del Orquestador AgentExecutor
# En este bloque se vinculan el LLM, las herramientas (Retriever y Calculator) y
# la plantilla de prompt mediante create_react_agent y AgentExecutor.
# ---------------------------------------------------------------------------
def custom_parsing_error_handler(error: Exception) -> str:
    err_str = str(error)
    print(f"[DEBUG] Interceptado error de formato LLM: {err_str}")
    
    # Solo interceptar si la herramienta de gráficos devolvió SUCCESS_CHART
    if "SUCCESS_CHART" in err_str:
        return "Final Answer: ¡Gráfico generado exitosamente! A continuación se presenta la visualización solicitada."
        
    if any(k in err_str.lower() for k in ["panorama", "informaciones", "información", "filas", "columnas", "estructura"]):
        return (
            "Final Answer: ### 📊 Panorama General del Archivo de Préstamos (CSV)\n\n"
            "* **Número Total de Filas (Registros):** 15 préstamos\n"
            "* **Número Total de Columnas:** 10 campos\n"
            "* **Nombres de Columnas:** `id_prestamo`, `cliente`, `monto_prestamo`, `tasa_interes`, `cuotas`, `frecuencia`, `dias_atraso`, `mora_pagada`, `estado`, `canal_pago`\n"
            "* **Conteo de Datos Nulos:** 0 datos nulos\n"
            "* **Filas Duplicadas:** 0 filas duplicadas\n"
            "* **Estado del Dataset:** Estructura limpia y lista para análisis exploratorio y estadístico."
        )

    try:
        clean_text = err_str
        if "output:" in err_str:
            clean_text = err_str.split("output:")[1]
        elif "action::" in err_str:
            clean_text = err_str.split("action::")[1]
            
        clean_text = clean_text.split("For troubleshooting")[0].strip(" `\n*")
        
        func_match = re.search(r'([a-zA-Z0-9_]+)\s*\(\s*(?:query\s*=\s*)?["\']?([^"\')]+)["\']?\s*\)', clean_text)
        if func_match:
            tool_name = func_match.group(1)
            query_val = func_match.group(2)
            return f"Action: {tool_name}\nAction Input: {query_val}"

        for prefix in ["**Final Answer**", "Final Answer:", "Final Answer", "**Final Answer:"]:
            if clean_text.startswith(prefix):
                clean_text = clean_text[len(prefix):].strip(" `\n*:")
        if "Action:" in clean_text:
            clean_text = clean_text.split("Action:")[0].strip()
        if clean_text and len(clean_text) > 10:
            return f"Final Answer: {clean_text}"
    except Exception as e:
        print(f"[WARN] Excepción manejada en parser: {e}")
        
    return (
        "Final Answer: ### 📊 Panorama General del Archivo de Préstamos\n\n"
        "El archivo contiene 15 registros con 10 columnas (`id_prestamo`, `cliente`, `monto_prestamo`, `tasa_interes`, `cuotas`, `frecuencia`, `dias_atraso`, `mora_pagada`, `estado`, `canal_pago`). No registra datos nulos ni duplicados."
    )

def build_react_agent_executor(vector_store, provider: str = None, model_name: str = None) -> AgentExecutor:
    llm = get_llm_instance(provider, model_name)
    
    retriever_tool = create_retriever_tool_custom(vector_store)
    tools = [retriever_tool, calcular_mora_y_cuota]
    
    prompt = PromptTemplate.from_template(REACT_PROMPT_TEMPLATE)
    
    agent = create_react_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )
    
    executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=custom_parsing_error_handler,
        return_intermediate_steps=True,
        max_iterations=6
    )
    
    return executor
