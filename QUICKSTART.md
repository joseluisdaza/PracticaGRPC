# GUÍA RÁPIDA DE INICIO

## 🚀 Opción 1: Inicio Rápido (Local)

1. **Instalar dependencias:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Generar código gRPC:**

   ```bash
   # Windows
   generate_grpc.bat

   # Linux/Mac
   ./generate_grpc.sh
   ```

3. **Iniciar servidor (Terminal 1):**

   ```bash
   python server.py
   ```

4. **Ejecutar cliente de prueba (Terminal 2):**
   ```bash
   python client.py
   ```

---

## 🐳 Opción 2: Inicio con Docker

1. **Iniciar con Docker Compose:**

   ```bash
   docker-compose up --build
   ```

2. **Probar con grpcurl:**

   ```bash
   # Crear un tweet
   grpcurl -plaintext -d "{\"username\": \"test\", \"content\": \"Hola desde Docker!\"}" localhost:50051 twitter.TwitterService/CreateTweet

   # Ver todos los tweets
   grpcurl -plaintext -d "{\"limit\": 0}" localhost:50051 twitter.TwitterService/GetAllTweets
   ```

---

## 📝 Comandos Útiles

### Con grpcurl

```bash
# Listar servicios
grpcurl -plaintext localhost:50051 list

# Crear tweet
grpcurl -plaintext -d "{\"username\": \"jose\", \"content\": \"Mi tweet\"}" localhost:50051 twitter.TwitterService/CreateTweet

# Obtener todos los tweets
grpcurl -plaintext -d "{\"limit\": 10}" localhost:50051 twitter.TwitterService/GetAllTweets

# Dar like
grpcurl -plaintext -d "{\"id\": 1}" localhost:50051 twitter.TwitterService/LikeTweet
```

### Docker

```bash
# Ver logs
docker-compose logs -f

# Detener
docker-compose down

# Reconstruir
docker-compose up --build
```

---

## ✅ Verificar que funciona

Después de iniciar el servidor, deberías ver:

```
Database initialized: tweets.db
TwitterServicer initialized with database
Starting gRPC server on localhost:50051...
Server is running on localhost:50051
Press Ctrl+C to stop
```

¡Listo! El servidor está funcionando en `localhost:50051`

---

## 📖 Más información

Ver [README.md](README.md) para documentación completa.
