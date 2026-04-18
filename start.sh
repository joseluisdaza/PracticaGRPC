#!/bin/bash

# Script para iniciar el proyecto Twitter gRPC

echo "============================================"
echo "  Twitter gRPC - Setup e Inicio"
echo "============================================"
echo ""

# Verificar si Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 no está instalado"
    echo "Por favor instala Python 3.11 o superior"
    exit 1
fi

echo "[1/4] Verificando Python... OK"
echo ""

# Verificar si existe venv
if [ ! -d "venv" ]; then
    echo "[2/4] Creando entorno virtual..."
    python3 -m venv venv
    echo "Entorno virtual creado."
else
    echo "[2/4] Entorno virtual ya existe... OK"
fi
echo ""

# Activar entorno virtual e instalar dependencias
echo "[3/4] Instalando dependencias..."
source venv/bin/activate
pip install -r requirements.txt > /dev/null 2>&1
echo "Dependencias instaladas."
echo ""

# Generar código gRPC si no existe
if [ ! -f "twitter_pb2.py" ]; then
    echo "[4/4] Generando código gRPC..."
    python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. twitter.proto
    echo "Código gRPC generado."
else
    echo "[4/4] Código gRPC ya existe... OK"
fi
echo ""

echo "============================================"
echo "  Setup completado!"
echo "============================================"
echo ""
echo "Opciones disponibles:"
echo "  1. Iniciar servidor"
echo "  2. Ejecutar cliente de demo"
echo "  3. Ejecutar cliente interactivo"
echo "  4. Salir"
echo ""

while true; do
    read -p "Selecciona una opción (1-4): " choice
    
    case $choice in
        1)
            echo ""
            echo "Iniciando servidor en localhost:50051..."
            echo "Presiona Ctrl+C para detener"
            echo ""
            python server.py
            break
            ;;
        2)
            echo ""
            echo "Ejecutando cliente de demo..."
            echo ""
            python client.py
            echo ""
            ;;
        3)
            echo ""
            echo "Iniciando cliente interactivo..."
            echo ""
            python interactive_client.py
            echo ""
            ;;
        4)
            echo ""
            echo "¡Hasta luego!"
            exit 0
            ;;
        *)
            echo "Opción inválida. Intenta de nuevo."
            ;;
    esac
done
