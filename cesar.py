def cifrado_cesar(texto, corrimiento):

    resultado = ""
    
    for char in texto:
        if char.isalpha():
            es_mayuscula = char.isupper()
            char = char.lower()
            
            char_cifrado = chr((ord(char) - ord('a') + corrimiento) % 26 + ord('a'))
            
            if es_mayuscula:
                char_cifrado = char_cifrado.upper()
            
            resultado += char_cifrado
        else:
            resultado += char
    
    return resultado

def main():
    texto = input("Ingrese el texto a cifrar: ")
    corrimiento = int(input("Ingrese el corrimiento: "))
    texto_cifrado = cifrado_cesar(texto, corrimiento)
    print(f"Texto original: {texto}")
    print(f"Texto cifrado: {texto_cifrado}")

if __name__ == "__main__":
    main()