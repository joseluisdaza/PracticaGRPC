# 📚 API Documentation - Twitter gRPC Service

## 🌐 Información General

- **Protocolo:** gRPC
- **Puerto:** 50051
- **Host:** localhost (configurable)
- **Formato de datos:** Protocol Buffers
- **Servicio:** `twitter.TwitterService`

## 📋 Endpoints (Métodos RPC)

### 1. CreateTweet

Crea un nuevo tweet.

**Request:**

```protobuf
message CreateTweetRequest {
  string username = 1;  // Requerido
  string content = 2;   // Requerido, máx 280 caracteres
}
```

**Response:**

```protobuf
message CreateTweetResponse {
  Tweet tweet = 1;
  bool success = 2;
  string message = 3;
}
```

**Validaciones:**

- `username` no puede estar vacío
- `content` no puede estar vacío
- `content` no puede exceder 280 caracteres

**Ejemplo (grpcurl):**

```bash
grpcurl -plaintext -d '{"username": "jose_dev", "content": "Mi primer tweet"}' \
  localhost:50051 twitter.TwitterService/CreateTweet
```

**Ejemplo (Python):**

```python
response = client.create_tweet("jose_dev", "Mi primer tweet")
```

---

### 2. GetTweet

Obtiene un tweet específico por su ID.

**Request:**

```protobuf
message GetTweetRequest {
  int32 id = 1;  // Requerido
}
```

**Response:**

```protobuf
message GetTweetResponse {
  Tweet tweet = 1;
  bool success = 2;
  string message = 3;
}
```

**Ejemplo (grpcurl):**

```bash
grpcurl -plaintext -d '{"id": 1}' \
  localhost:50051 twitter.TwitterService/GetTweet
```

**Ejemplo (Python):**

```python
response = client.get_tweet(1)
```

---

### 3. GetAllTweets

Obtiene todos los tweets, ordenados por fecha de creación (más recientes primero).

**Request:**

```protobuf
message GetAllTweetsRequest {
  int32 limit = 1;  // Opcional: 0 = todos, >0 = límite
}
```

**Response:**

```protobuf
message GetAllTweetsResponse {
  repeated Tweet tweets = 1;
  int32 count = 2;
}
```

**Ejemplo (grpcurl):**

```bash
# Obtener todos los tweets
grpcurl -plaintext -d '{"limit": 0}' \
  localhost:50051 twitter.TwitterService/GetAllTweets

# Obtener últimos 10 tweets
grpcurl -plaintext -d '{"limit": 10}' \
  localhost:50051 twitter.TwitterService/GetAllTweets
```

**Ejemplo (Python):**

```python
response = client.get_all_tweets(limit=10)
```

---

### 4. UpdateTweet

Actualiza el contenido de un tweet existente.

**Request:**

```protobuf
message UpdateTweetRequest {
  int32 id = 1;       // Requerido
  string content = 2; // Requerido, máx 280 caracteres
}
```

**Response:**

```protobuf
message UpdateTweetResponse {
  Tweet tweet = 1;
  bool success = 2;
  string message = 3;
}
```

**Validaciones:**

- `id` debe existir
- `content` no puede estar vacío
- `content` no puede exceder 280 caracteres

**Ejemplo (grpcurl):**

```bash
grpcurl -plaintext -d '{"id": 1, "content": "Tweet actualizado"}' \
  localhost:50051 twitter.TwitterService/UpdateTweet
```

**Ejemplo (Python):**

```python
response = client.update_tweet(1, "Tweet actualizado")
```

---

### 5. DeleteTweet

Elimina un tweet permanentemente.

**Request:**

```protobuf
message DeleteTweetRequest {
  int32 id = 1;  // Requerido
}
```

**Response:**

```protobuf
message DeleteTweetResponse {
  bool success = 1;
  string message = 2;
}
```

**Ejemplo (grpcurl):**

```bash
grpcurl -plaintext -d '{"id": 1}' \
  localhost:50051 twitter.TwitterService/DeleteTweet
```

**Ejemplo (Python):**

```python
response = client.delete_tweet(1)
```

---

### 6. LikeTweet

Incrementa el contador de "likes" de un tweet.

**Request:**

```protobuf
message LikeTweetRequest {
  int32 id = 1;  // Requerido
}
```

**Response:**

```protobuf
message LikeTweetResponse {
  Tweet tweet = 1;
  bool success = 2;
  string message = 3;
}
```

**Nota:** Cada llamada incrementa el contador en 1. No hay límite de likes por tweet.

**Ejemplo (grpcurl):**

```bash
grpcurl -plaintext -d '{"id": 1}' \
  localhost:50051 twitter.TwitterService/LikeTweet
```

**Ejemplo (Python):**

```python
response = client.like_tweet(1)
```

---

### 7. Retweet

Incrementa el contador de "retweets" de un tweet.

**Request:**

```protobuf
message RetweetRequest {
  int32 id = 1;  // Requerido
}
```

**Response:**

```protobuf
message RetweetResponse {
  Tweet tweet = 1;
  bool success = 2;
  string message = 3;
}
```

**Nota:** Cada llamada incrementa el contador en 1. No hay límite de retweets por tweet.

**Ejemplo (grpcurl):**

```bash
grpcurl -plaintext -d '{"id": 1}' \
  localhost:50051 twitter.TwitterService/Retweet
```

**Ejemplo (Python):**

```python
response = client.retweet(1)
```

---

### 8. GetTweetsByUser

Obtiene todos los tweets de un usuario específico.

**Request:**

```protobuf
message GetTweetsByUserRequest {
  string username = 1;  // Requerido
}
```

**Response:**

```protobuf
message GetTweetsByUserResponse {
  repeated Tweet tweets = 1;
  int32 count = 2;
}
```

**Ejemplo (grpcurl):**

```bash
grpcurl -plaintext -d '{"username": "jose_dev"}' \
  localhost:50051 twitter.TwitterService/GetTweetsByUser
```

**Ejemplo (Python):**

```python
response = client.get_tweets_by_user("jose_dev")
```

---

## 📦 Estructura del Mensaje Tweet

```protobuf
message Tweet {
  int32 id = 1;           // ID único del tweet
  string username = 2;    // Nombre de usuario del autor
  string content = 3;     // Contenido del tweet
  string created_at = 4;  // Fecha de creación (ISO 8601)
  int32 likes = 5;        // Número de likes
  int32 retweets = 6;     // Número de retweets
}
```

**Ejemplo de Tweet:**

```json
{
  "id": 1,
  "username": "jose_dev",
  "content": "¡Hola gRPC!",
  "created_at": "2026-04-18T10:30:00.123456",
  "likes": 5,
  "retweets": 2
}
```

---

## ⚠️ Códigos de Error

### Errores de Validación

| Código             | Mensaje                                      | Descripción                |
| ------------------ | -------------------------------------------- | -------------------------- |
| `INVALID_ARGUMENT` | "Username and content are required"          | Campos obligatorios vacíos |
| `INVALID_ARGUMENT` | "Tweet content cannot exceed 280 characters" | Contenido demasiado largo  |
| `NOT_FOUND`        | "Tweet with id X not found"                  | ID no existe en la BD      |

### Errores de Conexión

| Código              | Mensaje                  | Descripción                 |
| ------------------- | ------------------------ | --------------------------- |
| `UNAVAILABLE`       | Server connection failed | Servidor no disponible      |
| `DEADLINE_EXCEEDED` | Request timeout          | La petición tardó demasiado |

---

## 🔍 Reflection API

El servidor soporta gRPC reflection, lo que permite inspeccionar el servicio sin tener el archivo `.proto`:

```bash
# Listar servicios
grpcurl -plaintext localhost:50051 list

# Describir servicio
grpcurl -plaintext localhost:50051 describe twitter.TwitterService

# Describir método específico
grpcurl -plaintext localhost:50051 describe twitter.TwitterService.CreateTweet
```

---

## 📊 Límites y Restricciones

- **Tamaño máximo del contenido:** 280 caracteres
- **Tamaño máximo del username:** Sin límite explícito (recomendado: 50 caracteres)
- **Límite de tweets:** Sin límite (limitado por la capacidad de la BD)
- **Conexiones concurrentes:** 10 workers (configurable en `config.py`)
- **Timeout por defecto:** Sin timeout configurado

---

## 🔐 Seguridad

**Nota:** Esta implementación es para **desarrollo y aprendizaje**. En producción deberías implementar:

- ✅ Autenticación (tokens, JWT, OAuth)
- ✅ Autorización (permisos por usuario)
- ✅ Rate limiting
- ✅ SSL/TLS (usar `grpc.ssl_channel_credentials()`)
- ✅ Validación de entrada más estricta
- ✅ Sanitización de datos

---

## 📈 Mejores Prácticas

### 1. Manejo de Errores

Siempre verifica el campo `success` en las respuestas:

```python
response = client.create_tweet("user", "content")
if response.success:
    print(f"Tweet creado: {response.tweet.id}")
else:
    print(f"Error: {response.message}")
```

### 2. Cerrar Conexiones

Siempre cierra el cliente cuando termines:

```python
client = TwitterClient()
try:
    # operaciones
    pass
finally:
    client.close()
```

### 3. Timeouts

Configura timeouts para evitar esperas indefinidas:

```python
response = stub.CreateTweet(request, timeout=5.0)  # 5 segundos
```

---

## 🛠️ Herramientas Recomendadas

- **[grpcurl](https://github.com/fullstorydev/grpcurl):** Cliente de línea de comandos
- **[Postman](https://www.postman.com/):** Testing con interfaz gráfica (soporta gRPC)
- **[BloomRPC](https://github.com/bloomrpc/bloomrpc):** Cliente gRPC standalone
- **[grpcui](https://github.com/fullstorydev/grpcui):** Interfaz web para gRPC

---

## 📝 Ejemplos Adicionales

Ver el archivo [examples.py](examples.py) para más ejemplos de uso del cliente en Python.

---

## 🆘 Soporte

Para más información, consulta:

- [README.md](README.md) - Guía principal
- [QUICKSTART.md](QUICKSTART.md) - Inicio rápido
- [grpcurl_examples.sh](grpcurl_examples.sh) - Ejemplos con grpcurl
