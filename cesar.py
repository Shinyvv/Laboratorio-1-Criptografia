def cifrado_cesar(texto, corrimiento):
    """
    Cifra un texto usando el algoritmo César
    
    Args:
        texto (str): Texto a cifrar
        corrimiento (int): Número de posiciones a desplazar
    
    Returns:
        str: Texto cifrado
    """
    resultado = ""
    
    for char in texto:
        if char.isalpha():
            # Determinar si es mayúscula o minúscula
            es_mayuscula = char.isupper()
            char = char.lower()
            
            # Aplicar el corrimiento
            char_cifrado = chr((ord(char) - ord('a') + corrimiento) % 26 + ord('a'))
            
            # Mantener el caso original
            if es_mayuscula:
                char_cifrado = char_cifrado.upper()
            
            resultado += char_cifrado
        else:
            # Mantener caracteres no alfabéticos sin cambios
            resultado += char
    
    return resultado

def descifrado_cesar(texto, corrimiento):
    """
    Descifra un texto usando el algoritmo César
    
    Args:
        texto (str): Texto a descifrar
        corrimiento (int): Número de posiciones a desplazar (negativo para descifrar)
    
    Returns:
        str: Texto descifrado
    """
    return cifrado_cesar(texto, -corrimiento)

def main():
    print("=== LABORATORIO CRIPTOGRAFIA - CESAR ===")
    print("1. Cifrar mensaje")
    print("2. Descifrar mensaje interceptado")
    opcion = input("Seleccione una opción (1 o 2): ")
    
    if opcion == "1":
        # Solicitar datos al usuario para cifrar
        texto = input("Ingrese el texto a cifrar: ")
        corrimiento = int(input("Ingrese el corrimiento: "))
        
        # Cifrar el texto
        texto_cifrado = cifrado_cesar(texto, corrimiento)
        
        # Mostrar resultado
        print(f"Texto original: {texto}")
        print(f"Texto cifrado: {texto_cifrado}")
        
    elif opcion == "2":
        # Descifrar mensaje interceptado
        print("\n=== DESCIFRADO DE MENSAJE INTERCEPTADO ===")
        mensaje_interceptado = "Djxdqwh fror fror"  # Mensaje capturado del canal encubierto
        corrimiento_usado = 3  # Corrimiento detectado/conocido
        
        print(f"Mensaje interceptado: {mensaje_interceptado}")
        print(f"Corrimiento detectado: {corrimiento_usado}")
        
        # Descifrar
        mensaje_original = descifrado_cesar(mensaje_interceptado, corrimiento_usado)
        print(f"Mensaje original descifrado: {mensaje_original}")
        
        # Análisis de frecuencias (opcional)
        print(f"\n=== ANÁLISIS ===")
        print(f"Longitud del mensaje: {len(mensaje_interceptado)} caracteres")
        print(f"Método de transmisión: Canal encubierto ICMP")
        print(f"Cifrado utilizado: César con corrimiento {corrimiento_usado}")
        
    else:
        print("Opción no válida")

if __name__ == "__main__":
    main()