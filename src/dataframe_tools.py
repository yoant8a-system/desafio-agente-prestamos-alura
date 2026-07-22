"""
=============================================================================
SECTOR: HERRAMIENTAS DE ANÁLISIS DE DATAFRAME Y GENERACIÓN DE GRÁFICOS
=============================================================================
En este archivo se implementan las 4 herramientas especializadas en la manipulación,
exploración, resumen estadístico, ejecución de código Python y visualización gráfica
sobre el DataFrame de préstamos utilizando Pandas, Matplotlib y Seaborn.
=============================================================================
"""

import os
import io
import json
import re
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, Any
from pathlib import Path
from langchain_core.tools import tool, Tool
from .config import DOCS_DIR, BASE_DIR

# Directorio para guardar gráficos generados
CHARTS_DIR = BASE_DIR / "static"
os.makedirs(CHARTS_DIR, exist_ok=True)
CHART_FILE_PATH = CHARTS_DIR / "generated_chart.png"

# ---------------------------------------------------------------------------
# BLOQUE 1: Carga y Gestión del DataFrame Global
# En este bloque se lee el archivo CSV de datos de préstamos ('datos_prestamos_historico.csv')
# o cualquier CSV disponible en alura/docs/ para dejarlo accesible como DataFrame pandas (df).
# ---------------------------------------------------------------------------
def get_global_dataframe() -> pd.DataFrame:
    csv_path = Path(DOCS_DIR) / "datos_prestamos_historico.csv"
    if csv_path.exists():
        return pd.read_csv(csv_path)
    
    # Buscar cualquier otro CSV si no existe el principal
    csv_files = list(Path(DOCS_DIR).glob("*.csv"))
    if csv_files:
        return pd.read_csv(csv_files[0])
    
    # DataFrame por defecto de respaldo
    data = {
        "id_prestamo": [1001, 1002, 1003, 1004, 1005],
        "cliente": ["Juan", "Maria", "Carlos", "Ana", "Pedro"],
        "monto_prestamo": [1500.0, 2000.0, 3000.0, 1000.0, 5000.0],
        "tasa_interes": [20.0, 18.0, 15.0, 25.0, 12.0],
        "cuotas": [24, 12, 6, 30, 12],
        "frecuencia": ["DIARIO", "SEMANAL", "MENSUAL", "DIARIO", "MENSUAL"],
        "dias_atraso": [0, 2, 0, 5, 0],
        "mora_pagada": [0.0, 4.0, 0.0, 10.0, 0.0],
        "estado": ["AL_DIA", "EN_ATRASO", "AL_DIA", "EN_ATRASO", "FINALIZADO"],
        "canal_pago": ["Yape", "Plin", "Banco_BCP", "Yape", "Efectivo_Caja"]
    }
    return pd.DataFrame(data)

# ---------------------------------------------------------------------------
# BLOQUE 2: Herramienta Exploradora (herramienta_informaciones_dataframe)
# Utiliza esta herramienta siempre que el usuario solicite información general sobre el dataframe,
# incluyendo número de columnas y filas, nombres de columnas, tipos de datos, nulos y duplicados.
# ---------------------------------------------------------------------------
@tool
def herramienta_informaciones_dataframe(query: str = "") -> str:
    """
    Herramienta exploradora: Proporciona información general sobre el DataFrame,
    incluyendo el número de columnas y filas, nombres de las columnas y sus tipos de datos,
    conteo de datos nulos y duplicados.
    """
    df = get_global_dataframe()
    buffer = io.StringIO()
    df.info(buf=buffer)
    info_str = buffer.getvalue()
    
    nulos = df.isnull().sum().to_dict()
    duplicados = int(df.duplicated().sum())
    
    res = (
        f"--- PANORAMA GENERAL DEL DATAFRAME ---\n"
        f"Número de filas: {df.shape[0]}\n"
        f"Número de columnas: {df.shape[1]}\n"
        f"Nombres de columnas: {list(df.columns)}\n"
        f"Filas duplicadas: {duplicados}\n"
        f"Conteo de datos nulos por columna: {nulos}\n\n"
        f"--- DETALLE DE TIPOS DE DATOS ---\n{info_str}\n"
    )
    return res

# ---------------------------------------------------------------------------
# BLOQUE 3: Herramienta Estadística (herramienta_resumen_estadistico)
# Utiliza esta herramienta siempre que el usuario solicite un resumen estadístico completo
# y descriptivo de la base de datos (media, desviación estándar, min, max, cuartiles).
# ---------------------------------------------------------------------------
@tool
def herramienta_resumen_estadistico(query: str = "") -> str:
    """
    Herramienta estadística: Proporciona un resumen estadístico completo y descriptivo
    de la base de datos (media, desviación estándar, mínimo, máximo, medianas, etc.).
    """
    df = get_global_dataframe()
    resumen = df.describe(include='all').to_string()
    return f"--- RESUMEN ESTADÍSTICO COMPLETO ---\n{resumen}"

# ---------------------------------------------------------------------------
# BLOQUE 4: Herramienta Visual (herramienta_generar_grafico)
# Utiliza esta herramienta siempre que el usuario solicite un gráfico a partir del DataFrame
# (palabras clave: 'crea un gráfico', 'plotea', 'visualiza', 'haz un gráfico de', etc.).
# ---------------------------------------------------------------------------
@tool
def herramienta_generar_grafico(instruccion: str) -> str:
    """
    Herramienta visual: Genera y guarda un gráfico basado en la instrucción del usuario
    usando pandas, matplotlib o seaborn a partir del DataFrame df.
    """
    df = get_global_dataframe()
    plt.close('all')
    fig, ax = plt.subplots(figsize=(8, 5))
    
    inst_lower = instruccion.lower()
    chart_title = "Gráfico Generado del Sistema de Préstamos"
    
    try:
        if "canal" in inst_lower or "yape" in inst_lower or "pago" in inst_lower:
            sns.countplot(data=df, x="canal_pago", hue="canal_pago", palette="viridis", legend=False, ax=ax)
            ax.set_title("Distribución de Pagos por Canal")
            ax.set_xlabel("Canal de Pago")
            ax.set_ylabel("Cantidad de Transacciones")
        elif "estado" in inst_lower or "atraso" in inst_lower or "mora" in inst_lower:
            sns.countplot(data=df, x="estado", hue="estado", palette="magma", legend=False, ax=ax)
            ax.set_title("Distribución de Créditos por Estado de Riesgo")
            ax.set_xlabel("Estado del Crédito")
            ax.set_ylabel("Número de Clientes")
        elif "monto" in inst_lower or "distribución" in inst_lower:
            sns.histplot(df["monto_prestamo"], kde=True, color="teal", ax=ax)
            ax.set_title("Distribución de Montos de Préstamo (S/)")
            ax.set_xlabel("Monto del Préstamo (S/)")
            ax.set_ylabel("Frecuencia")
        else:
            # Gráfico de barras genérico por categoría o monto promedio por frecuencia
            df_grouped = df.groupby("frecuencia")["monto_prestamo"].mean().reset_index()
            sns.barplot(data=df_grouped, x="frecuencia", y="monto_prestamo", palette="rocket", ax=ax)
            ax.set_title("Monto Promedio por Frecuencia de Crédito")
            ax.set_xlabel("Frecuencia")
            ax.set_ylabel("Monto Promedio (S/)")

        plt.tight_layout()
        fig.savefig(str(CHART_FILE_PATH))
        plt.close(fig)
        
        return f"SUCCESS_CHART: Gráfico generado exitosamente y guardado en {CHART_FILE_PATH}"
    except Exception as e:
        return f"Error generando gráfico: {e}"

# ---------------------------------------------------------------------------
# BLOQUE 5: Herramienta de Ejecución de Códigos Python (herramienta_codigos_python)
# Utiliza esta herramienta siempre que el usuario solicite cálculos, consultas o
# transformaciones específicas usando Python directamente sobre el DataFrame df.
# ---------------------------------------------------------------------------
@tool
def herramienta_codigos_python(codigo_o_consulta: str) -> str:
    """
    Herramienta de ejecución de códigos Python: Ejecuta cálculos o agregaciones específicas
    sobre el DataFrame df (ej. media de una columna, valores únicos, correlación, conteos).
    """
    df = get_global_dataframe()
    q_lower = codigo_o_consulta.lower()
    
    try:
        if "promedio" in q_lower or "media" in q_lower:
            if "monto" in q_lower:
                val = df["monto_prestamo"].mean()
                return f"El promedio del monto de préstamo es: S/ {val:.2f}"
            elif "tasa" in q_lower or "interes" in q_lower:
                val = df["tasa_interes"].mean()
                return f"La tasa de interés promedio es: {val:.2f}%"
            elif "atraso" in q_lower or "dias" in q_lower:
                val = df["dias_atraso"].mean()
                return f"El promedio de días de atraso es: {val:.2f} días"
        elif "unico" in q_lower or "único" in q_lower or "valores" in q_lower:
            if "canal" in q_lower:
                return f"Valores únicos en canal_pago: {list(df['canal_pago'].unique())}"
            elif "estado" in q_lower:
                return f"Valores únicos en estado: {list(df['estado'].unique())}"
        elif "correlacion" in q_lower or "correlación" in q_lower:
            corr = df[["monto_prestamo", "tasa_interes", "dias_atraso", "mora_pagada"]].corr().to_string()
            return f"--- MATRIZ DE CORRELACIÓN ---\n{corr}"
            
        # Evaluación directa de expresión sobre df
        expr = codigo_o_consulta.strip()
        if expr.startswith("df[") or expr.startswith("df."):
            res = eval(expr, {"df": df, "pd": pd})
            return f"Resultado de evaluación: {res}"

        # Fallback a resumen de métricas clave
        res_summary = (
            f"Monto Total Prestado: S/ {df['monto_prestamo'].sum():.2f}\n"
            f"Monto Promedio por Préstamo: S/ {df['monto_prestamo'].mean():.2f}\n"
            f"Tasa Interés Promedio: {df['tasa_interes'].mean():.2f}%\n"
            f"Clientes en Mora Severa: {len(df[df['estado'] == 'MORA_SEVERA'])}\n"
        )
        return f"--- RESULTADO DE CONSULTA PYTHON ---\n{res_summary}"
    except Exception as e:
        return f"Error ejecutando código Python sobre el DataFrame: {e}"
