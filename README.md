# Agente Inteligente RAG & Data Analyst - Sistema de Micropréstamos (Fintech)
> **Desafío Alura Agente Inteligente | LangGraph (StateGraph) + LangChain + FAISS + Despliegue en Oracle Cloud Infrastructure (OCI Always Free)**

[![LangGraph](https://img.shields.io/badge/Orquestador-LangGraph_v0.1-purple.svg)](https://python.langchain.com/docs/langgraph/)
[![LangChain](https://img.shields.io/badge/Framework-LangChain_v0.2-green.svg)](https://python.langchain.com/)
[![FAISS](https://img.shields.io/badge/Vector_Store-FAISS-blue.svg)](https://github.com/facebookresearch/faiss)
[![Ollama](https://img.shields.io/badge/Local_LLM-Ollama-black.svg)](https://ollama.com/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-red.svg)](https://streamlit.io/)
[![OCI](https://img.shields.io/badge/Cloud-Oracle_OCI_Free_Tier-red.svg)](https://www.oracle.com/cloud/free/)

---

## 1. Descripción General del Proyecto

Este proyecto consiste en un **Agente Inteligente RAG & Data Analyst** desarrollado en **Python con LangChain y LangGraph**, diseñado para resolver consultas normativas, operativas y realizar análisis de datos y gráficos del **Sistema de Micropréstamos (Fintech)**.

El sistema cuenta con **6 herramientas especializadas**:
1. **`herramienta_informaciones_dataframe` (Exploradora):** Información general del DataFrame (filas, columnas, nombres, tipos de datos, nulos y duplicados).
2. **`herramienta_resumen_estadistico` (Estadística):** Resumen estadístico descriptivo completo (media, desviación estándar, min, max, cuartiles de todo el DataFrame).
3. **`herramienta_generar_grafico` (Visual):** Generación automática y visualización de gráficos (Matplotlib / Seaborn) cuando el usuario solicita "crea un gráfico", "plotea", "visualiza", etc.
4. **`herramienta_codigos_python` (Ejecución Python):** Ejecución de consultas o cálculos específicos sobre el DataFrame (promedios, correlaciones, valores únicos).
5. **`buscar_politicas_prestamos` (RAG Vectorial):** Recuperación semántica sobre las políticas normativas en el almacén vectorial FAISS.
6. **`calcular_mora_y_cuota` (Calculadora):** Cálculo determinista de cuotas e intereses sin alucinaciones numéricas.

---

## 2. Tecnologías y Herramientas Utilizadas

* **Lenguaje:** Python 3.11+
* **Orquestador de Estados:** LangGraph (`StateGraph`, `START`, `END`) / LangChain v0.2
* **Base de Datos Vectorial:** FAISS (Facebook AI Similarity Search)
* **Modelos de Lenguaje (LLM):** Ollama (`llama3.2:3b`), Groq (`llama-3.3-70b-versatile`), Google Gemini (`gemini-2.0-flash-lite`), OpenAI (`gpt-4o-mini`)
* **Embeddings:** Ollama `nomic-embed-text` / HuggingFace `sentence-transformers/all-MiniLM-L6-v2`
* **Librerías de Análisis y Gráficos:** Pandas, Matplotlib, Seaborn
* **Interfaz de Usuario:** Streamlit Web App
* **Contenedores y Nube:** Docker / Docker Compose / Oracle Cloud Infrastructure (OCI Always Free Tier)

---

## 3. Estructura del Repositorio

```text
alura/
├── docs/                                   # Base de conocimiento y dataset de préstamos
│   ├── 01_reglamento_y_politicas_prestamos.md # Políticas de crédito, evaluación, cuotas e intereses
│   ├── 02_politica_mora_y_cobranzas.md        # Reglas de morosidad, condonaciones y penalidades
│   ├── 03_faq_notificaciones_y_pagos.csv      # Preguntas frecuentes sobre Yape, Plin y transferencias
│   ├── 04_seguridad_y_prevencion_fraude.md    # Control de caja, bóveda y prevención de fraudes
│   └── datos_prestamos_historico.csv          # Dataset para análisis de datos y gráficos
├── src/                                    # Código fuente del Agente RAG & Data Analyst
│   ├── __init__.py
│   ├── config.py                           # Carga de variables de entorno (.env) y configuración global
│   ├── document_loader.py                  # Tokenización y Chunking (RecursiveCharacterTextSplitter)
│   ├── vector_store.py                     # Indexación y persistencia vectorial con FAISS
│   ├── agent_tools.py                      # Herramientas RAG y Calculadora determinista
│   ├── dataframe_tools.py                  # 4 Herramientas de análisis de datos y gráficos
│   ├── langgraph_agent.py                  # Orquestación LangGraph (StateGraph, START, END)
│   ├── react_agent.py                      # Agente ReAct con AgentExecutor y parsers
│   └── utils.py                            # Formateador de trazas ReAct
├── app.py                                  # Aplicación web interactiva en Streamlit
├── requirements.txt                        # Dependencias del proyecto
├── .env.example                            # Plantilla de variables de entorno
├── Dockerfile                              # Imagen Docker optimizada para OCI
├── docker-compose.yml                      # Orquestación Docker para producción
└── README.md                               # Documentación oficial del proyecto
```

---

## 4. Ejemplos de Preguntas y Respuestas del Agente

### Ejemplo 1: Consulta Exploratoria sobre el DataFrame
* **Pregunta:** *"Dame un panorama general sobre el archivo de préstamos"*
* **Herramienta Ejecutada:** `herramienta_informaciones_dataframe`
* **Respuesta Esperada:** Muestra el total de filas (15), columnas (10), nombres de campos (`monto_prestamo`, `tasa_interes`, `cuotas`, `estado`, `canal_pago`), tipos de datos (float64, int64, str) y confirma la ausencia de datos nulos o duplicados.

### Ejemplo 2: Resumen Estadístico Descriptivo del Portafolio
* **Pregunta:** *"Dame un resumen estadístico completo de la base de datos"*
* **Herramienta Ejecutada:** `herramienta_resumen_estadistico`
* **Respuesta Esperada:** Genera la tabla descriptiva completa (`count`, `mean`, `std`, `min`, `25%`, `50%`, `75%`, `max`) indicando un monto promedio prestado de S/ 2,126.67, una tasa de interés promedio de 18.47% y un máximo de 15 días de atraso.

### Ejemplo 3: Generación de Gráficos Visuales
* **Pregunta:** *"Plotea la distribución del monto de préstamo por canal de pago"*
* **Herramienta Ejecutada:** `herramienta_generar_grafico`
* **Respuesta Esperada:** Genera automáticamente el gráfico de conteo y distribución de transacciones por canal (Yape, Plin, BCP, BBVA, Efectivo Caja) y lo renderiza de forma interactiva en la interfaz web de Streamlit.

### Ejemplo 4: Cálculo Específico de Métricas de Negocio en Python
* **Pregunta:** *"¿Cuál es la tasa de interés promedio y el monto total prestado?"*
* **Herramienta Ejecutada:** `herramienta_codigos_python`
* **Respuesta Esperada:** Ejecuta la agregación sobre el DataFrame e informa que el monto total prestado asciende a S/ 31,900.00 con una tasa de interés promedio del 18.47%.

### Ejemplo 5: Búsqueda Normativa RAG de Políticas de Condonación y Mora
* **Pregunta:** *"¿Quién puede condonar moras y cuál es el procedimiento en el sistema?"*
* **Herramienta Ejecutada:** `buscar_politicas_prestamos`
* **Respuesta Esperada:** Consulta el índice FAISS y detalla que el Asesor no puede condonar moras, el Supervisor puede autorizar hasta un 50% por motivos de salud/emergencia, y el Administrador es el único facultado para condonar hasta el 100% ingresando al módulo Caja / Registrar Pago.

### Ejemplo 6: Simulador Determinista de Cuota y Mora por Atraso
* **Pregunta:** *"Calcula la cuota para un préstamo de 2000 soles a 12 cuotas con tasa de 18% y 5 días de atraso diario"*
* **Herramienta Ejecutada:** `calcular_mora_y_cuota`
* **Respuesta Esperada:** Realiza el cálculo numérico determinista e informa que el interés total es S/ 360.00, el monto de deuda original es S/ 2,360.00, cada cuota es de S/ 196.67, la penalidad acumulada por 5 días de atraso a S/ 2.00/día es de S/ 10.00, y el total a liquidar a la fecha asciende a S/ 2,370.00.