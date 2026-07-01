"""
vision.py — Módulo de análisis de imágenes con Google Gemini AI
El Arqui | Proyecto Final UTEPSA | Ciencias de la Computación 1

Devuelve una lista detallada de ítems con cantidades (no solo totales).
"""

import json
import google.generativeai as genai

_model = genai.GenerativeModel("gemini-2.5-flash")


def analizar_imagen(image_data: bytes, contexto_precios: str) -> dict:
    """
    Analiza una imagen de construcción y devuelve una lista detallada de ítems.

    Args:
        image_data: bytes de la imagen (JPG, PNG, WEBP).
        contexto_precios: string con los precios del catálogo de la BD.

    Returns:
        dict con:
          - descripcion (str): descripción breve de la construcción
          - tiempo (int): semanas estimadas
          - items (list): cada elemento tiene nombre, categoria, unidad, cantidad

    Raises:
        ValueError: si la IA devuelve un formato inesperado.
    """

    prompt = f"""Eres un arquitecto y presupuestador experto en Bolivia.
Analiza esta imagen de una construcción y genera un presupuesto ITEMIZADO detallado.

CATÁLOGO DE PRECIOS DISPONIBLE (usa EXACTAMENTE estos nombres):
{contexto_precios}

INSTRUCCIONES:
1. Estima visualmente la escala y complejidad de la construcción.
2. Selecciona SOLO ítems del catálogo de arriba (usa el nombre exacto).
3. Estima cantidades realistas según lo visible en la imagen.
4. Incluye materiales, mano de obra, y equipos necesarios.
5. Selecciona entre 8 y 20 ítems distintos.

Devuelve ÚNICAMENTE este JSON (sin texto extra, sin bloques de código):
{{
  "descripcion": "<descripción breve de la construcción, máximo 100 caracteres>",
  "tiempo": <número entero de semanas>,
  "items": [
    {{
      "nombre": "<nombre exacto del ítem del catálogo>",
      "categoria": "<categoria exacta: Material Base, Acabado, Mano de Obra, o Equipo>",
      "unidad": "<unidad del catálogo>",
      "cantidad": <número decimal positivo>
    }}
  ]
}}"""

    response = _model.generate_content([
        prompt,
        {"mime_type": "image/jpeg", "data": image_data}
    ])

    if not response.text:
        raise ValueError("La IA no devolvió ninguna respuesta.")

    texto = response.text.strip()
    # Limpiar bloques markdown si la IA los incluye
    if "```" in texto:
        texto = texto.split("```")[1]
        if texto.startswith("json"):
            texto = texto[4:]
        texto = texto.strip()

    try:
        datos = json.loads(texto)
    except json.JSONDecodeError as e:
        raise ValueError(f"JSON inválido de la IA: {e}\nTexto recibido: {texto[:300]}")

    if "items" not in datos or not isinstance(datos["items"], list):
        raise ValueError("La respuesta de la IA no tiene la clave 'items' o no es lista.")

    if not isinstance(datos.get("tiempo"), (int, float)):
        datos["tiempo"] = 8

    datos["tiempo"] = int(datos["tiempo"])

    return datos
