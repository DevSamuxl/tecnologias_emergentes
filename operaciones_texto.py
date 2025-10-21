from transformers import pipeline  # Permite acceder a modelos de IA de (NLP)
# como traducción, análisis de sentimientos, generación de texto, clasificación,
# respuesta a preguntas, etc. Los modelos provienen de Hugging Face y están entrenados
# con arquitecturas como BERT, GPT, T5, etc.
import pyttsx3  # Permite convertir texto a voz en modo offline.
from traductor import traductor  # Libreria local para traducir un texto

def gen_text():
    """
    Traduce un texto proporcionado por el usuario del español al inglés, genera una continuación utilizando un modelo de lenguaje (GPT-2), y traduce el resultado generado de vuelta al español para su visualización.

    Proceso:
      1. Solicita al usuario que ingrese un texto base en español.
      2. Traduce el texto al inglés utilizando la función `traductor()`.
      3. Utiliza el modelo GPT-2 de Hugging Face para generar una continuación del texto.
      4. Traduce el texto generado (máximo 500 caracteres) del inglés al español.
      5. Imprime el texto final traducido en español.

    Requiere:
    - La función `traductor(texto, idioma, modo=1)` para traducción automática.
    - La librería `transformers` de Hugging Face con el modelo `"gpt2"` descargado.

    Salida:
    - Muestra en consola el texto generado y traducido al español.
    """
    
    texto = traductor("Digite el texto base :", "es|en")
    # Cargar el modelo de generación de texto
    generador = pipeline("text-generation", model="gpt2")
    # Generar texto a partir de una entrada
    resultado = generador(texto, max_length=250, num_return_sequences=1, truncation=True)
    Texto_generado = resultado[0]['generated_text']
    #print("Texto generado en inglés:", Texto_generado)
    print("\n Texto generado en español:", traductor(Texto_generado[0:500], "en|es", 0))

def traductor_nlp(texto):
    """
    Traduce un texto del español al inglés utilizando un modelo de traducción neuronal. 
    Utiliza el modelo 'Helsinki-NLP/opus-mt-es-en' a través del pipeline de Hugging Face. 
    
    Parámetros:
        texto (str): Texto en español que se desea traducir.
        
    Imprime la traducción al inglés en consola.
    """
    # Cargar el modelo de traducción
    traductor = pipeline("translation", model="Helsinki-NLP/opus-mt-es-en")
    # Traducir texto
    texto_en = traductor(texto)[0]['translation_text']
    print("Traducción:", texto_en)

def text_to_audio(texto):
    """  
    Convierte un texto en audio y lo guarda como un archivo WAV.  
    Parámetros:  
    |    texto (str): El texto que se desea convertir a voz.  
    El archivo de audio se guarda como 'output.wav' en el directorio actual.  
    """  
    engine = pyttsx3.init() # Inicializar el motor de texto a voz  
    # Configurar propiedades de voz (opcional)  
    engine.setProperty("rate", 150) # Velocidad del habla  
    engine.setProperty("volume", 1.0) # Volumen (0.0 a 1.0)  
    engine.save_to_file(texto, "output.wav") # Generar audio y guardarlo en un archivo  
    engine.runAndWait() # Reproducir el audio  
    print("Audio generado: output.wav")

def audio_to_text():
    """  
    Transcribe el contenido de un archivo de audio a texto utilizando un modelo preentrenado.  
    El modelo utilizado es 'openai/whisper-small' a través del pipeline de Hugging Face.  
    El archivo de audio debe estar en formato compatible (ej. MP3, WAV) y nombrado como 'audio.mp3'.  
    Imprime en consola el texto transcrito del audio.  
    """  
    # Cargar el modelo de transcripción de audio  
    stt = pipeline("automatic-speech-recognition", model="openai/whisper-small")  

    # Convertir audio a texto  
    audio_path = "audio.mp3"  # Reemplázalo con la ruta de tu archivo  
    resultado = stt(audio_path)  

    print("Texto transcrito:", resultado["text"])

def traducir():
    texto_base = "Introduzca el texto a traducir: "
    while True:
        lang = input("Seleccione una operación:\n"
                    "1 -> Español a ingles\n"
                    "2 -> Ingles a español\n"
                    "3 -> Español a portugues\n"
                    "4 -> Portugues a español\n"
                    "5 -> Español a italiano\n"
                    "6 -> Italiano a español\n"
                    "7 -> Español a frances\n"
                    "8 -> Frances a Español\n"
                    "0 -> Salir\n"
                    "Opción: ").strip()
        
        if lang == "0":
            print("fin traductor")
            break
        elif lang == "1":
            l = "es|en"
            texto = input(texto_base)
            print(traductor(texto, l, 1))
        elif lang == "2":
            l = "en|es"
            texto = input(texto_base)
            print(traductor(texto, l, 1))
        elif lang == "3":
            l = "es|pt"
            texto = input(texto_base)
            print(traductor(texto, l, 1))
        elif lang == "4":
            l = "pt|es"
            texto = input(texto_base)
            print(traductor(texto, l, 1))
        elif lang == "5":
            l = "es|it"
            texto = input(texto_base)
            print(traductor(texto, l, 1))
        elif lang == "6":
            l = "it|es"
            texto = input(texto_base)
            print(traductor(texto, l, 1))
        elif lang == "7":
            l = "es|fr"
            texto = input(texto_base)
            print(traductor(texto, l, 1))
        elif lang == "8":
            l = "fr|es"
            texto = input(texto_base)
            print(traductor(texto, l, 1))
        else:
            print("Seleccione una opción valida")