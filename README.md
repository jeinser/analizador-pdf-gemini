# Analizador Inteligente de Documentos y Manuales PDF con Gemini

Herramienta interactiva desarrollada en Python que utiliza la **API de Archivos de Google Gemini (`google-genai`)** para cargar documentos PDF directamente en la nube, comprender su contenido técnico o financiero y responder preguntas precisas en lenguaje natural.

## Funcionalidades Principales
* **Carga Nativa de PDF (`client.files.upload`):** Procesamiento directo de manuales técnicos, planos, presupuestos y facturas sin necesidad de extraer texto manualmente.
* **Consultas Contextuales:** Respuestas estrictamente basadas en el contenido del documento adjunto para evitar alucinaciones.
* **Manejo de Errores en Producción:** Implementación de bloques `try/except` para garantizar estabilidad ante picos de demanda del servidor sin interrumpir la sesión de trabajo.

## Tecnologías Utilizadas
* **Lenguaje:** Python 3
* **Inteligencia Artificial:** Google Gemini API (`google-genai`)

## Cómo ejecutarlo
1. Clona este repositorio e instala la librería oficial:
   ```bash
   pip install google-genai
   ```
2. Configura tu clave de Google AI Studio en las variables de entorno (`GEMINI_API_KEY`).
3. Ejecuta el programa:
   ```bash
   python analizador_documento_pdf.py
   ```
