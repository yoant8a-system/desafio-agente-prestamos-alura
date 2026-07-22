"""
=============================================================================
HERRAMIENTAS (TOOLS) DEL AGENTE REACT
=============================================================================
En este archivo se construyen las herramientas que el Agente ReAct puede invocar.
Incluye una herramienta de cálculo matemático determinista y una herramienta de
búsqueda semántica en la base de datos vectorial ChromaDB.
=============================================================================
"""

import json
import re
from langchain_core.tools import tool
from typing import Dict, Any

# ---------------------------------------------------------------------------
# BLOQUE 1: Herramienta Matemática de Cálculo de Créditos y Moras
# En este bloque se define la herramienta 'calcular_mora_y_cuota' decorada con @tool.
# Procesa la entrada en formato flexible (String o JSON), extrae montos, tasas,
# cuotas y días de atraso, y realiza el cálculo sin alucinaciones numéricas.
# ---------------------------------------------------------------------------
@tool
def calcular_mora_y_cuota(query: str) -> str:
    """
    Herramienta matemática para calcular el costo total del préstamo, valor de cuota y penalidad por mora diaria.
    """
    monto_prestamo = 1000.0
    tasa_interes_porcentaje = 20.0
    cuotas = 24
    dias_atraso = 0
    es_diario = True

    try:
        q_str = str(query).strip()
        if q_str.startswith("{"):
            data = json.loads(q_str)
            monto_prestamo = float(data.get("monto_prestamo", 1000.0))
            tasa_interes_porcentaje = float(data.get("tasa_interes_porcentaje", 20.0))
            cuotas = int(data.get("cuotas", 24))
            dias_atraso = int(data.get("dias_atraso", 0))
            es_diario = bool(data.get("es_diario", True))
        else:
            m_monto = re.search(r"monto(?:_prestamo)?\s*[:=]\s*([\d\.]+)", q_str, re.I)
            m_tasa = re.search(r"tasa(?:_interes_porcentaje|_interes)?\s*[:=]\s*([\d\.]+)", q_str, re.I)
            m_cuotas = re.search(r"cuotas?\s*[:=]\s*(\d+)", q_str, re.I)
            m_atraso = re.search(r"dias(?:_atraso)?\s*[:=]\s*(\d+)", q_str, re.I)

            if m_monto:
                monto_prestamo = float(m_monto.group(1))
            if m_tasa:
                tasa_interes_porcentaje = float(m_tasa.group(1))
            if m_cuotas:
                cuotas = int(m_cuotas.group(1))
            if m_atraso:
                dias_atraso = int(m_atraso.group(1))

            if not (m_monto or m_tasa or m_cuotas):
                nums = [float(x) for x in re.findall(r"[\d\.]+", q_str)]
                if len(nums) >= 1:
                    monto_prestamo = nums[0]
                if len(nums) >= 2:
                    tasa_interes_porcentaje = nums[1]
                if len(nums) >= 3:
                    cuotas = int(nums[2])
                if len(nums) >= 4:
                    dias_atraso = int(nums[3])
    except Exception as e:
        print(f"[WARN] Error procesando parámetros del cálculo: {e}")

    if monto_prestamo <= 0 or cuotas <= 0:
        return "Error: El monto del préstamo y las cuotas deben ser mayores a cero."
        
    interes_total = monto_prestamo * (tasa_interes_porcentaje / 100.0)
    monto_total_pagar = monto_prestamo + interes_total
    valor_cuota = monto_total_pagar / cuotas
    
    mora_diaria_tarifa = 2.0 if es_diario else 5.0
    mora_total = dias_atraso * mora_diaria_tarifa if dias_atraso > 0 else 0.0
    
    monto_final_con_mora = monto_total_pagar + mora_total
    
    res = (
        f"--- CÁLCULO DE CRÉDITO Y MORA ---\n"
        f"Monto Principal: S/ {monto_prestamo:.2f}\n"
        f"Interés Aplicado ({tasa_interes_porcentaje}%): S/ {interes_total:.2f}\n"
        f"Monto Total de Deuda Original: S/ {monto_total_pagar:.2f}\n"
        f"Número de Cuotas: {cuotas}\n"
        f"Valor por Cuota: S/ {valor_cuota:.2f}\n"
        f"Días de Atraso: {dias_atraso} días\n"
        f"Penalidad por Mora Diaria ({'S/ 2.00 diario' if es_diario else 'S/ 5.00 diario'}): S/ {mora_total:.2f}\n"
        f"Total a Liquidar a la Fecha: S/ {monto_final_con_mora:.2f}\n"
    )
    return res

# ---------------------------------------------------------------------------
# BLOQUE 2: Herramienta de Búsqueda Semántica en la Base Vectorial (FAISS Retriever)
# En este bloque se construye la herramienta 'buscar_politicas_prestamos' que
# invoca la búsqueda por similitud de coseno en FAISS (k=4 fragmentos) y formatea los
# resultados indicando la fuente documental de origen.
# ---------------------------------------------------------------------------
def create_retriever_tool_custom(vector_store):
    retriever = vector_store.as_retriever(search_kwargs={"k": 4})
    
    @tool
    def buscar_politicas_prestamos(query: str) -> str:
        """
        Consulta la base de conocimiento oficial del Sistema de Micropréstamos.
        """
        docs = retriever.invoke(query)
        if not docs:
            return "No se encontraron políticas o documentos relevantes para esta consulta."
        
        results = []
        for i, d in enumerate(docs, 1):
            source = d.metadata.get("source_name", "Documento")
            results.append(f"--- FUENTE [{i}]: {source} ---\n{d.page_content}\n")
        return "\n".join(results)
        
    return buscar_politicas_prestamos
