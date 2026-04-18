"# 🐦 Twitter-like Microservicio con gRPC

Proyecto de microservicio desarrollado con Python y gRPC que simula funcionalidades básicas de Twitter, incluyendo operaciones CRUD completas para tweets.

## 📋 Características

- ✅ **CRUD completo** de tweets (Create, Read, Update, Delete)
- ✅ **Base de datos SQLite** para persistencia de datos
- ✅ **Operaciones adicionales**: Like, Retweet, búsqueda por usuario
- ✅ **Cliente gRPC** para interactuar con el servicio
- ✅ **Containerización** con Docker y docker-compose
- ✅ **Validaciones** de negocio (límite de 280 caracteres)

## 🏗️ Arquitectura

```
┌─────────────┐       gRPC        ┌─────────────┐       SQL        ┌──────────┐
│   Cliente   │ ◄──────────────► │   Servidor  │ ◄──────────────► │  SQLite  │
│  (Python)   │    Protobuf      │   (Python)  │                  │   DB     │
└─────────────┘                   └─────────────┘                  └──────────┘
```

## 📁 Estructura del Proyecto

```
PracticaGRPC/
├── twitter.proto          # Definición del servicio gRPC
├── server.py             # Implementación del servidor gRPC
├── client.py             # Cliente de demostración
├── database.py           # Capa de acceso a datos (SQLite)
├── config.py             # Configuración del servidor
├── requirements.txt      # Dependencias de Python
├── Dockerfile           # Imagen Docker del servidor
├── docker-compose.yml   # Orquestación con Docker Compose
├── generate_grpc.bat    # Script para generar código gRPC (Windows)
├── generate_grpc.sh     # Script para generar código gRPC (Linux/Mac)
└── README.md           # Este archivo
```

## 🚀 Instalación y Configuración

### Opción 1: Instalación Local

#### 1. Clonar el repositorio o descargar los archivos

```bash
cd PracticaGRPC
```

#### 2. Crear entorno virtual (recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

#### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

#### 4. Generar código gRPC desde el archivo .proto

```bash
# Windows
generate_grpc.bat

# Linux/Mac
chmod +x generate_grpc.sh
./generate_grpc.sh

# O manualmente:
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. twitter.proto
```

Esto generará los archivos:

- `twitter_pb2.py` (Mensajes Protocol Buffer)
- `twitter_pb2_grpc.py` (Servicios gRPC)

### Opción 2: Instalación con Docker

#### 1. Construir y ejecutar con Docker Compose

```bash
docker-compose up --build
```

El servidor estará disponible en `localhost:50051`

## 🎯 Uso del Servicio

### Iniciar el Servidor

```bash
python server.py
```

Salida esperada:

```
Database initialized: tweets.db
TwitterServicer initialized with database
Starting gRPC server on localhost:50051...
Server is running on localhost:50051
Press Ctrl+C to stop
```

### Ejecutar el Cliente de Demostración

En otra terminal:

```bash
python client.py
```

El cliente ejecutará una demostración completa de todas las operaciones:

1. ✅ Crear tweets
2. ✅ Obtener todos los tweets
3. ✅ Obtener un tweet específico
4. ✅ Actualizar un tweet
5. ✅ Dar like a un tweet
6. ✅ Retweet
7. ✅ Obtener tweets por usuario
8. ✅ Eliminar un tweet

## 🔧 Operaciones Disponibles

### 1. CreateTweet

Crea un nuevo tweet

**Request:**

```python
{
  "username": "jose_dev",
  "content": "¡Mi primer tweet con gRPC! 🚀"
}
```

**Response:**

```python
{
  "tweet": {
    "id": 1,
    "username": "jose_dev",
    "content": "¡Mi primer tweet con gRPC! 🚀",
    "created_at": "2026-04-18T10:30:00",
    "likes": 0,
    "retweets": 0
  },
  "success": true,
  "message": "Tweet created successfully"
}
```

### 2. GetTweet

Obtiene un tweet por ID

### 3. GetAllTweets

Obtiene todos los tweets (con opción de límite)

### 4. UpdateTweet

Actualiza el contenido de un tweet

### 5. DeleteTweet

Elimina un tweet

### 6. LikeTweet

Incrementa el contador de likes

### 7. Retweet

Incrementa el contador de retweets

### 8. GetTweetsByUser

Obtiene todos los tweets de un usuario específico

## 📡 Pruebas con grpcurl

Instala grpcurl: https://github.com/fullstorydev/grpcurl

### Listar servicios disponibles

```bash
grpcurl -plaintext localhost:50051 list
```

### Describir el servicio

```bash
grpcurl -plaintext localhost:50051 describe twitter.TwitterService
```

### Crear un tweet

```bash
grpcurl -plaintext -d '{\"username\": \"test_user\", \"content\": \"Tweet desde grpcurl!\"}' localhost:50051 twitter.TwitterService/CreateTweet
```

### Obtener todos los tweets

```bash
grpcurl -plaintext -d '{\"limit\": 10}' localhost:50051 twitter.TwitterService/GetAllTweets
```

### Obtener un tweet específico

```bash
grpcurl -plaintext -d '{\"id\": 1}' localhost:50051 twitter.TwitterService/GetTweet
```

### Dar like a un tweet

```bash
grpcurl -plaintext -d '{\"id\": 1}' localhost:50051 twitter.TwitterService/LikeTweet
```

### Eliminar un tweet

```bash
grpcurl -plaintext -d '{\"id\": 1}' localhost:50051 twitter.TwitterService/DeleteTweet
```

## 🧪 Pruebas con Postman

1. Abrir Postman
2. Crear una nueva request de tipo **gRPC**
3. Ingresar la URL: `localhost:50051`
4. Importar el archivo `twitter.proto`
5. Seleccionar el método deseado (ej: `CreateTweet`)
6. Enviar el request con los datos en formato JSON

## 📊 Estructura de la Base de Datos

**Tabla: tweets**

| Campo      | Tipo    | Descripción                   |
| ---------- | ------- | ----------------------------- |
| id         | INTEGER | ID único (autoincremental)    |
| username   | TEXT    | Nombre de usuario             |
| content    | TEXT    | Contenido del tweet (máx 280) |
| created_at | TEXT    | Fecha de creación (ISO 8601)  |
| likes      | INTEGER | Contador de likes             |
| retweets   | INTEGER | Contador de retweets          |

## 🐳 Docker

### Construir la imagen

```bash
docker build -t twitter-grpc .
```

### Ejecutar el contenedor

```bash
docker run -p 50051:50051 twitter-grpc
```

### Con Docker Compose

```bash
# Iniciar
docker-compose up -d

# Ver logs
docker-compose logs -f

# Detener
docker-compose down
```

## ⚙️ Configuración

Editar `config.py` para cambiar configuraciones:

```python
# Server configuration
GRPC_SERVER_HOST = 'localhost'
GRPC_SERVER_PORT = 50051

# Database configuration
DATABASE_NAME = 'tweets.db'

# Server settings
MAX_WORKERS = 10
```

## 🔍 Validaciones

- ✅ Username y content son requeridos
- ✅ Content no puede exceder 280 caracteres
- ✅ IDs deben existir para operaciones de lectura/actualización/eliminación
- ✅ Manejo de errores con mensajes descriptivos

## 📝 Notas Técnicas

- **Protocol Buffers**: Serialización eficiente de datos
- **gRPC**: Comunicación de alta performance basada en HTTP/2
- **SQLite**: Base de datos embebida, ideal para desarrollo
- **Arquitectura de capas**: Separación entre servidor, lógica de negocio y acceso a datos

## 🛠️ Tecnologías Utilizadas

- **Python 3.11+**
- **gRPC** (grpcio, grpcio-tools)
- **Protocol Buffers** (protobuf)
- **SQLite3**
- **Docker** y **Docker Compose**

## 📚 Recursos Adicionales

- [Documentación oficial de gRPC](https://grpc.io/)
- [Protocol Buffers Guide](https://protobuf.dev/)
- [grpcurl GitHub](https://github.com/fullstorydev/grpcurl)

## 👨‍💻 Autor

Desarrollado como práctica de microservicios con gRPC

## 📄 Licencia

Proyecto educativo - Libre uso para aprendizaje

---

⭐ **¡Disfruta construyendo microservicios con gRPC!** ⭐"
