# Laboratorio 1 - Criptografía

Este repositorio contiene la implementación del Laboratorio 1 de Criptografía, que incluye cifrado César y canales encubiertos usando ICMP.

## Contenido

### Archivos principales:
- `cesar.py` - Implementación del cifrado César
- `pingv4.py` - Emisor de canal encubierto ICMP
- `icmp_listener.py` - Receptor de canal encubierto ICMP  
- `criptoanalisis.py` - Programa de criptoanálisis para descifrar mensajes

### Documentación:
- `Informe_Laboratorio_1__2025___Sem_2_.pdf` - Enunciado del laboratorio

## Uso

### Cifrado César
```bash
python3 cesar.py
```

### Canal encubierto ICMP

**Receptor** (ejecutar primero):
```bash
sudo python3 icmp_listener.py
```

**Emisor**:
```bash
sudo python3 pingv4.py
```

### Criptoanálisis
```bash
python3 criptoanalisis.py
```

## Características del Laboratorio

- ✅ Cifrado César con corrimiento configurable
- ✅ Canal encubierto usando paquetes ICMP
- ✅ Captura y análisis con Wireshark
- ✅ Criptoanálisis automatizado con análisis de frecuencias
- ✅ Detección automática del mensaje más probable

## Requisitos

- Python 3.x
- Privilegios de root (para sockets raw)
- Wireshark (opcional, para análisis visual)

## Autor

Desarrollado para el curso de Criptografía - 2025
