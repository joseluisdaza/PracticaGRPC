@echo off
REM Script para iniciar el proyecto Twitter gRPC

echo ============================================
echo   Twitter gRPC - Setup e Inicio
echo ============================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en el PATH
    echo Por favor instala Python 3.11 o superior
    pause
    exit /b 1
)

echo [1/4] Verificando Python... OK
echo.

REM Verificar si existe venv
if not exist "venv\" (
    echo [2/4] Creando entorno virtual...
    python -m venv venv
    echo Entorno virtual creado.
) else (
    echo [2/4] Entorno virtual ya existe... OK
)
echo.

REM Activar entorno virtual e instalar dependencias
echo [3/4] Instalando dependencias...
call venv\Scripts\activate.bat
pip install -r requirements.txt >nul 2>&1
echo Dependencias instaladas.
echo.

REM Generar código gRPC si no existe
if not exist "twitter_pb2.py" (
    echo [4/4] Generando codigo gRPC...
    python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. twitter.proto
    echo Codigo gRPC generado.
) else (
    echo [4/4] Codigo gRPC ya existe... OK
)
echo.

echo ============================================
echo   Setup completado!
echo ============================================
echo.
echo Opciones disponibles:
echo   1. Iniciar servidor
echo   2. Ejecutar cliente de demo
echo   3. Ejecutar cliente interactivo
echo   4. Salir
echo.

:menu
set /p choice="Selecciona una opcion (1-4): "

if "%choice%"=="1" (
    echo.
    echo Iniciando servidor en localhost:50051...
    echo Presiona Ctrl+C para detener
    echo.
    python server.py
    goto end
)

if "%choice%"=="2" (
    echo.
    echo Ejecutando cliente de demo...
    echo.
    python client.py
    echo.
    goto menu
)

if "%choice%"=="3" (
    echo.
    echo Iniciando cliente interactivo...
    echo.
    python interactive_client.py
    echo.
    goto menu
)

if "%choice%"=="4" (
    goto end
)

echo Opcion invalida. Intenta de nuevo.
goto menu

:end
echo.
echo Hasta luego!
pause
