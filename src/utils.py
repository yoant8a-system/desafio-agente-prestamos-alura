"""
=============================================================================
SECTOR: UTILIDADES Y FORMATEO DE TRAZAS REACT
=============================================================================
En este archivo se incluyen las funciones auxiliares encargadas de procesar y
formatear los pasos intermedios de razonamiento (Thought, Action, Observation)
para su renderizado en la interfaz gráfica de Streamlit.
=============================================================================
"""

from typing import List, Dict, Any

# ---------------------------------------------------------------------------
# BLOQUE 1: Formateador de Pasos Intermedios ReAct
# En este bloque se transforman los objetos de ejecuciones intermedias del agente
# en diccionarios estructurados para ser desplegados en el acordeón de la UI.
# ---------------------------------------------------------------------------
def format_intermediate_steps(steps: List[Any]) -> List[Dict[str, str]]:
    formatted = []
    for step in steps:
        action = step[0]
        observation = step[1]
        tool_name = getattr(action, "tool", "Herramienta")
        # Omitir excepciones internas de depuración para presentar una traza limpia
        if tool_name == "_Exception":
            continue
        formatted.append({
            "tool": tool_name,
            "input": str(getattr(action, "tool_input", "")),
            "log": getattr(action, "log", ""),
            "output": str(observation)
        })
    return formatted
