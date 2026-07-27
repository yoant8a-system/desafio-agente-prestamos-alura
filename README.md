# Agente Inteligente RAG & Data Analyst - Sistema de Micropréstamos (Fintech)

> **Desafío Alura Agente Inteligente | LangGraph (StateGraph) + LangChain + FAISS + Despliegue en Oracle Cloud Infrastructure (OCI Always Free)**

[![LangGraph](https://img.shields.io/badge/Orquestador-LangGraph_v0.1-purple.svg)](https://python.langchain.com/docs/langgraph/)
[![LangChain](https://img.shields.io/badge/Framework-LangChain_v0.2-green.svg)](https://python.langchain.com/)
[![FAISS](https://img.shields.io/badge/Vector_Store-FAISS-blue.svg)](https://github.com/facebookresearch/faiss)
[![Ollama](https://img.shields.io/badge/Local_LLM-Ollama-black.svg)](https://ollama.com/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-red.svg)](https://streamlit.io/)
[![OCI](https://img.shields.io/badge/Cloud-Oracle_OCI_Free_Tier-red.svg)](https://www.oracle.com/cloud/free/)

---

## Estado del Proyecto

Actualmente el sistema se encuentra desplegado y operativo utilizando **Groq como proveedor del modelo LLM**.

La integración con **Ollama en infraestructura local** requiere mejoras debido a las limitaciones del modelo actualmente utilizado y su rendimiento dentro del entorno desplegado.

Aplicación desplegada en Oracle Cloud Infrastructure:

http://157.137.224.153:8501/

---

# 1. Descripción General del Proyecto

Este proyecto consiste en un **Agente Inteligente RAG & Data Analyst**, desarrollado en **Python utilizando LangChain y LangGraph**, diseñado para resolver consultas normativas, operativas y realizar análisis de datos y generación de gráficos sobre el **Sistema de Micropréstamos (Fintech)**.

El sistema cuenta con **6 herramientas especializadas**:

1. **`herramienta_informaciones_dataframe` (Exploradora):** Obtiene información general del DataFrame, incluyendo cantidad de filas, columnas, nombres, tipos de datos, valores nulos y registros duplicados.

2. **`herramienta_resumen_estadistico` (Estadística):** Genera un resumen estadístico descriptivo completo del DataFrame (media, desviación estándar, valores mínimos, máximos y cuartiles).

3. **`herramienta_generar_grafico` (Visualización):** Genera automáticamente gráficos utilizando Matplotlib y Seaborn cuando el usuario solicita análisis visual mediante instrucciones como "crea un gráfico", "visualiza" o similares.

4. **`herramienta_codigos_python` (Ejecución Python):** Permite ejecutar consultas y cálculos específicos sobre el DataFrame, como promedios, correlaciones y valores únicos.

5. **`buscar_politicas_prestamos` (RAG Vectorial):** Realiza recuperación semántica sobre las políticas normativas almacenadas en el índice vectorial FAISS.

6. **`calcular_mora_y_cuota` (Calculadora Determinista):** Realiza cálculos de cuotas e intereses mediante lógica determinista, evitando respuestas numéricas generadas por el modelo.

---

# 2. Tecnologías y Herramientas Utilizadas

- **Lenguaje:** Python 3.11+
- **Orquestador de Estados:** LangGraph (`StateGraph`, `START`, `END`) / LangChain v0.2
- **Base de Datos Vectorial:** FAISS (Facebook AI Similarity Search)
- **Modelos de Lenguaje (LLM):** Ollama (`llama3.2:3b`), Groq (`llama-3.3-70b-versatile`), Google Gemini (`gemini-2.0-flash-lite`), OpenAI (`gpt-4o-mini`)
- **Modelos de Embeddings:** Ollama `nomic-embed-text` / HuggingFace `sentence-transformers/all-MiniLM-L6-v2`
- **Análisis de Datos y Visualización:** Pandas, Matplotlib, Seaborn
- **Interfaz de Usuario:** Streamlit Web App
- **Contenedores y Nube:** Docker, Docker Compose y Oracle Cloud Infrastructure (OCI Always Free Tier)
- **Antigravity IDE:** Editor de código con inteligencia artificial integrada, utilizado para desarrollar y mantener el proyecto.

---

# 3. Estructura del Repositorio

```text
alura/
├── docs/                                   # Base de conocimiento y datasets del sistema
│   ├── 01_reglamento_y_politicas_prestamos.md # Políticas de crédito, evaluación, cuotas e intereses
│   ├── 02_politica_mora_y_cobranzas.md        # Reglas de morosidad, condonaciones y penalidades
│   ├── 03_faq_notificaciones_y_pagos.csv      # Preguntas frecuentes sobre Yape, Plin y transferencias
│   ├── 04_seguridad_y_prevencion_fraude.md    # Control de caja, bóveda y prevención de fraudes
│   └── datos_prestamos_historico.csv          # Dataset para análisis y generación de gráficos

├── src/                                    # Código fuente del Agente RAG & Data Analyst
│   ├── config.py                           # Gestión de variables de entorno (.env) y configuración global
│   ├── document_loader.py                  # Carga, tokenización y división de documentos (Chunking)
│   ├── vector_store.py                     # Indexación y persistencia vectorial mediante FAISS
│   ├── agent_tools.py                      # Herramientas RAG y calculadora determinista
│   ├── dataframe_tools.py                  # Herramientas de análisis de datos y generación de gráficos
│   ├── langgraph_agent.py                  # Orquestación mediante LangGraph (StateGraph, START, END)
│   ├── react_agent.py                      # Agente ReAct con AgentExecutor y parsers
│   └── utils.py                            # Formateador de trazas ReAct

├── app.py                                  # Aplicación web interactiva desarrollada con Streamlit
├── requirements.txt                        # Dependencias del proyecto
├── .env.example                            # Plantilla de variables de entorno
├── Dockerfile                              # Imagen Docker optimizada para OCI
├── docker-compose.yml                      # Configuración de servicios mediante Docker Compose
└── README.md                               # Documentación oficial del proyecto
```

---

# 4. Ejemplos de Consultas y Resultados del Agente

## Ejemplo 1: Consulta Exploratoria del DataFrame

- **Pregunta:** *"Dame un panorama general sobre el archivo de préstamos"*
- **Herramienta Ejecutada:** `herramienta_informaciones_dataframe`
- **Resultado Esperado:** Muestra información general del DataFrame, incluyendo el total de filas (15), columnas (10), nombres de campos (`monto_prestamo`, `tasa_interes`, `cuotas`, `estado`, `canal_pago`), tipos de datos (`float64`, `int64`, `str`) y confirma la ausencia de valores nulos o registros duplicados.

---

## Ejemplo 2: Resumen Estadístico Descriptivo del Portafolio

- **Pregunta:** *"Dame un resumen estadístico completo de la base de datos"*
- **Herramienta Ejecutada:** `herramienta_resumen_estadistico`
- **Resultado Esperado:** Genera la tabla estadística descriptiva completa (`count`, `mean`, `std`, `min`, `25%`, `50%`, `75%`, `max`), indicando un monto promedio prestado de S/ 2,126.67, una tasa de interés promedio de 18.47% y un máximo de 15 días de atraso.

---

## Ejemplo 3: Generación de Gráficos Visuales

- **Pregunta:** *"Genera un gráfico de la distribución del monto de préstamo por canal de pago"*
- **Herramienta Ejecutada:** `herramienta_generar_grafico`
- **Resultado Esperado:** Genera automáticamente un gráfico de conteo y distribución de transacciones por canal de pago (`Yape`, `Plin`, `BCP`, `BBVA`, `Efectivo Caja`) y lo renderiza de forma interactiva dentro de la interfaz web desarrollada en Streamlit.

---

## Ejemplo 4: Cálculo de Métricas de Negocio mediante Python

- **Pregunta:** *"¿Cuál es la tasa de interés promedio y el monto total prestado?"*
- **Herramienta Ejecutada:** `herramienta_codigos_python`
- **Resultado Esperado:** Ejecuta una agregación sobre el DataFrame e informa que el monto total prestado asciende a S/ 31,900.00, con una tasa de interés promedio del 18.47%.

---

## Ejemplo 5: Recuperación Normativa RAG sobre Políticas de Condonación y Mora

- **Pregunta:** *"¿Quién puede condonar moras y cuál es el procedimiento en el sistema?"*
- **Herramienta Ejecutada:** `buscar_politicas_prestamos`
- **Resultado Esperado:** Consulta el índice vectorial FAISS y proporciona información normativa indicando que el Asesor no puede condonar moras, el Supervisor puede autorizar hasta un 50% por motivos de salud o emergencia, y el Administrador es el único rol autorizado para realizar condonaciones de hasta el 100% mediante el módulo Caja / Registrar Pago.

---

## Ejemplo 6: Simulador Determinista de Cuota e Interés por Atraso

- **Pregunta:** *"Calcula la cuota para un préstamo de 2000 soles a 12 cuotas con tasa de 18% y 5 días de atraso diario"*
- **Herramienta Ejecutada:** `calcular_mora_y_cuota`
- **Resultado Esperado:** Realiza el cálculo numérico determinista e informa que el interés total es S/ 360.00, el monto de deuda original es S/ 2,360.00, cada cuota corresponde a S/ 196.67, la penalidad acumulada por 5 días de atraso a S/ 2.00/día es de S/ 10.00 y el total a liquidar a la fecha asciende a S/ 2,370.00.

![Mi imagen](cap1.png)
![Mi imagen2](cap2.png)
