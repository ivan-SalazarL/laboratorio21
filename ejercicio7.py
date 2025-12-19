def copiar_texto(origen, destino):

    try:
        with open(origen, "r", encoding="utf-8") as f:
            contenido = f.read()
        with open(destino, "w", encoding="utf-8") as f:
            f.write(contenido)
        print(f"Archivo de texto copiado de '{origen}' a '{destino}'")
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{origen}'")
    except Exception as e:
        print(f"Error inesperado: {e}")

def copiar_binario(origen, destino):

    try:
        with open(origen, "rb") as f:
            contenido = f.read()
        with open(destino, "wb") as f:
            f.write(contenido)
        print(f"Archivo binario copiado de '{origen}' a '{destino}'")
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{origen}'")
    except Exception as e:
        print(f"Error inesperado: {e}")

if __name__ == "__main__":
 
    archivo_texto_origen = "archivos/origen.txt"
    archivo_texto_destino = "archivos/copia.txt"

    archivo_binario_origen = "archivos/imagen.png"
    archivo_binario_destino = "archivos/imagen_copia.png"

    copiar_texto(archivo_texto_origen, archivo_texto_destino)
    copiar_binario(archivo_binario_origen, archivo_binario_destino)
