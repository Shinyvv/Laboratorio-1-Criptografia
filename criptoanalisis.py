#!/usr/bin/env python3
"""
Programa de Criptoanálisis para Cifrado César
Analiza mensaje interceptado y encuentra el corrimiento más probable
"""

import re
from collections import Counter

class CriptoanalisisCesar:
    def __init__(self):
        # Frecuencias típicas de letras en español (%)
        self.frecuencias_espanol = {
            'e': 13.68, 'a': 12.53, 'o': 8.68, 'i': 6.25, 's': 7.98,
            'n': 6.71, 'r': 6.87, 't': 4.63, 'l': 4.97, 'u': 3.93,
            'd': 5.86, 'c': 4.68, 'm': 3.15, 'p': 2.51, 'b': 1.42,
            'g': 1.01, 'v': 0.90, 'y': 0.90, 'q': 0.88, 'h': 0.70,
            'f': 0.70, 'z': 0.52, 'j': 0.44, 'ñ': 0.31, 'x': 0.22,
            'k': 0.02, 'w': 0.02
        }
        
        # Palabras comunes en español para validación
        self.palabras_comunes = [
            'el', 'la', 'de', 'que', 'y', 'a', 'en', 'un', 'es', 'se',
            'no', 'te', 'lo', 'le', 'da', 'su', 'por', 'son', 'con',
            'para', 'al', 'del', 'los', 'las', 'una', 'como', 'todo',
            'hola', 'si', 'me', 'tu', 'muy', 'mas', 'este', 'esta',
            'amor', 'vida', 'casa', 'agua', 'sol', 'luna', 'dia',
            'aguante', 'colo', 'colon'
        ]

    def descifrar_cesar(self, texto, corrimiento):
        """Descifra texto con cifrado César"""
        resultado = ""
        for char in texto:
            if char.isalpha():
                es_mayuscula = char.isupper()
                char = char.lower()
                char_descifrado = chr((ord(char) - ord('a') - corrimiento) % 26 + ord('a'))
                if es_mayuscula:
                    char_descifrado = char_descifrado.upper()
                resultado += char_descifrado
            else:
                resultado += char
        return resultado

    def calcular_puntuacion_frecuencia(self, texto):
        """Calcula puntuación basada en frecuencias de letras en español"""
        texto_limpio = re.sub(r'[^a-záéíóúñü]', '', texto.lower())
        if not texto_limpio:
            return 0
        
        contador = Counter(texto_limpio)
        total_letras = len(texto_limpio)
        puntuacion = 0
        
        for letra, frecuencia in contador.items():
            frecuencia_relativa = (frecuencia / total_letras) * 100
            if letra in self.frecuencias_espanol:
                # Penalizar diferencias grandes con las frecuencias esperadas
                diferencia = abs(frecuencia_relativa - self.frecuencias_espanol[letra])
                puntuacion -= diferencia
            else:
                puntuacion -= 1  # Penalizar caracteres no esperados
        
        return puntuacion

    def calcular_puntuacion_palabras(self, texto):
        """Calcula puntuación basada en palabras comunes encontradas"""
        palabras = re.findall(r'[a-záéíóúñü]+', texto.lower())
        puntuacion = 0
        
        for palabra in palabras:
            if palabra in self.palabras_comunes:
                puntuacion += len(palabra) * 2  # Más puntos para palabras más largas
        
        return puntuacion

    def es_texto_coherente(self, texto):
        """Evalúa si el texto parece coherente en español"""
        # Verificar si tiene vocales y consonantes balanceadas
        vocales = len(re.findall(r'[aeiouáéíóúü]', texto.lower()))
        consonantes = len(re.findall(r'[bcdfghjklmnñpqrstvwxyz]', texto.lower()))
        
        if vocales + consonantes == 0:
            return False
        
        ratio_vocales = vocales / (vocales + consonantes)
        # En español, aprox. 40-50% son vocales
        return 0.3 <= ratio_vocales <= 0.6

    def analizar_mensaje(self, mensaje_cifrado):
        """Analiza el mensaje interceptado con todos los corrimientos posibles"""
        print("=" * 80)
        print("🔍 CRIPTOANÁLISIS DEL MENSAJE INTERCEPTADO")
        print("=" * 80)
        print(f"📨 Mensaje interceptado: '{mensaje_cifrado}'")
        print(f"📊 Longitud: {len(mensaje_cifrado)} caracteres")
        print("\n🔄 Probando todos los corrimientos posibles (0-25):")
        print("-" * 80)
        
        resultados = []
        
        for corrimiento in range(26):
            mensaje_descifrado = self.descifrar_cesar(mensaje_cifrado, corrimiento)
            
            # Calcular puntuaciones
            puntuacion_freq = self.calcular_puntuacion_frecuencia(mensaje_descifrado)
            puntuacion_palabras = self.calcular_puntuacion_palabras(mensaje_descifrado)
            es_coherente = self.es_texto_coherente(mensaje_descifrado)
            
            # Puntuación total
            puntuacion_total = puntuacion_freq + puntuacion_palabras
            if es_coherente:
                puntuacion_total += 10  # Bonus por coherencia
            
            resultados.append({
                'corrimiento': corrimiento,
                'mensaje': mensaje_descifrado,
                'puntuacion_freq': puntuacion_freq,
                'puntuacion_palabras': puntuacion_palabras,
                'coherente': es_coherente,
                'puntuacion_total': puntuacion_total
            })
            
            # Mostrar resultado
            estado = "✅" if es_coherente else "❌"
            print(f"Corrimiento {corrimiento:2d}: '{mensaje_descifrado}' {estado} (Score: {puntuacion_total:.1f})")
        
        # Encontrar el mejor resultado
        mejor_resultado = max(resultados, key=lambda x: x['puntuacion_total'])
        
        print("\n" + "=" * 80)
        print("🎯 ANÁLISIS COMPLETADO")
        print("=" * 80)
        
        # Mostrar top 3 candidatos
        resultados_ordenados = sorted(resultados, key=lambda x: x['puntuacion_total'], reverse=True)
        
        print("\n🏆 TOP 3 CANDIDATOS MÁS PROBABLES:")
        print("-" * 50)
        
        for i, resultado in enumerate(resultados_ordenados[:3]):
            color = "🟢" if i == 0 else "🟡" if i == 1 else "🟠"
            print(f"{color} #{i+1} | Corrimiento {resultado['corrimiento']:2d} | Score: {resultado['puntuacion_total']:6.1f}")
            print(f"     Mensaje: '{resultado['mensaje']}'")
            print(f"     Coherente: {'Sí' if resultado['coherente'] else 'No'}")
            print()
        
        # Mensaje más probable en verde
        print("🎉 MENSAJE MÁS PROBABLE:")
        print(f"🟢 Corrimiento: {mejor_resultado['corrimiento']}")
        print(f"🟢 Mensaje original: '{mejor_resultado['mensaje']}'")
        print(f"🟢 Puntuación: {mejor_resultado['puntuacion_total']:.1f}")
        
        return mejor_resultado

def main():
    # Mensaje interceptado del canal encubierto ICMP
    mensaje_interceptado = "Djxdqwh fror fror"
    
    print("🔐 PROGRAMA DE CRIPTOANÁLISIS - LABORATORIO DE CRIPTOGRAFÍA")
    print("Desarrollado para análisis de cifrado César")
    print()
    
    # Crear analizador
    analizador = CriptoanalisisCesar()
    
    # Analizar mensaje
    resultado = analizador.analizar_mensaje(mensaje_interceptado)
    
    print("\n" + "=" * 80)
    print("📋 RESUMEN DEL ANÁLISIS")
    print("=" * 80)
    print(f"🔤 Mensaje cifrado interceptado: {mensaje_interceptado}")
    print(f"🔑 Corrimiento más probable: {resultado['corrimiento']}")
    print(f"📝 Mensaje descifrado: {resultado['mensaje']}")
    print(f"🎯 Método de interceptación: Canal encubierto ICMP")
    print(f"📊 Algoritmo de análisis: Frecuencias + Palabras comunes")
    print("=" * 80)

if __name__ == "__main__":
    main()
