import os
from google import genai

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY", "COLOCA_TU_API_KEY_AQUI"))

print("=== ANALIZADOR DE MANUALES Y DOCUMENTOS PDF CON GEMINI ===")
ruta_pdf = input("Arrastra aqui el archivo PDF o escribe su nombre (ej. presupuesto_excel_final.pdf): ").strip('"')

if not os.path.exists(ruta_pdf):
    print("No encuentro ese archivo PDF. Verifica el nombre o arrastra el archivo a la ventana.")
    exit()

print("Subiendo y leyendo el documento PDF en Gemini (esto tarda unos segundos)...")
archivo_subido = client.files.upload(file=ruta_pdf)

print("\nDocumento cargado con exito. Ya puedes hacerle preguntas.")
print("Escribe 'salir' para cerrar el programa.\n")

while True:
    pregunta = input("Haz una pregunta sobre el PDF: ")
    
    if pregunta.lower() == "salir":
        print("Cerrando analizador...")
        break
        
    print("Consultando documento...")
    
    try:
        response = client.models.generate_content(
            model="models/gemini-3.5-flash-lite",
            contents=[
                archivo_subido,
                f"Responde de forma clara, tecnica y precisa basandote unicamente en el documento adjunto. Pregunta: {pregunta}"
            ]
        )
        print("\n--- RESPUESTA DE GEMINI ---")
        print(response.text)
        print("-" * 50)
    except Exception as e:
        print("\nEl servidor de Google esta ocupado en este instante. Intenta hacer tu pregunta de nuevo.\n")