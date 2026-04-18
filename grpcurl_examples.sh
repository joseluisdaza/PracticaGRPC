# Ejemplos de comandos grpcurl para el servicio Twitter

## Prerequisitos
# Instalar grpcurl: https://github.com/fullstorydev/grpcurl
# O con chocolatey (Windows): choco install grpcurl
# O con homebrew (Mac): brew install grpcurl

# ============================================
# LISTAR SERVICIOS
# ============================================

# Ver todos los servicios disponibles
grpcurl -plaintext localhost:50051 list

# Ver métodos del servicio TwitterService
grpcurl -plaintext localhost:50051 list twitter.TwitterService

# Describir el servicio
grpcurl -plaintext localhost:50051 describe twitter.TwitterService

# Describir un método específico
grpcurl -plaintext localhost:50051 describe twitter.TwitterService.CreateTweet

# ============================================
# CREATE - Crear tweets
# ============================================

# Crear primer tweet
grpcurl -plaintext -d "{\"username\": \"jose_dev\", \"content\": \"Mi primer tweet con gRPC!\"}" localhost:50051 twitter.TwitterService/CreateTweet

# Crear segundo tweet
grpcurl -plaintext -d "{\"username\": \"maria_tech\", \"content\": \"Aprendiendo microservicios con Python y gRPC\"}" localhost:50051 twitter.TwitterService/CreateTweet

# Crear tercer tweet
grpcurl -plaintext -d "{\"username\": \"jose_dev\", \"content\": \"gRPC es increíblemente rápido y eficiente\"}" localhost:50051 twitter.TwitterService/CreateTweet

# Crear tweet con emojis
grpcurl -plaintext -d "{\"username\": \"tech_news\", \"content\": \"🚀 Las últimas novedades en tecnología 💻\"}" localhost:50051 twitter.TwitterService/CreateTweet

# ============================================
# READ - Leer tweets
# ============================================

# Obtener tweet por ID
grpcurl -plaintext -d "{\"id\": 1}" localhost:50051 twitter.TwitterService/GetTweet

# Obtener todos los tweets
grpcurl -plaintext -d "{\"limit\": 0}" localhost:50051 twitter.TwitterService/GetAllTweets

# Obtener últimos 5 tweets
grpcurl -plaintext -d "{\"limit\": 5}" localhost:50051 twitter.TwitterService/GetAllTweets

# Obtener tweets de un usuario específico
grpcurl -plaintext -d "{\"username\": \"jose_dev\"}" localhost:50051 twitter.TwitterService/GetTweetsByUser

# ============================================
# UPDATE - Actualizar tweets
# ============================================

# Actualizar contenido de un tweet
grpcurl -plaintext -d "{\"id\": 1, \"content\": \"Mi primer tweet ACTUALIZADO con gRPC!\"}" localhost:50051 twitter.TwitterService/UpdateTweet

# ============================================
# DELETE - Eliminar tweets
# ============================================

# Eliminar un tweet
grpcurl -plaintext -d "{\"id\": 3}" localhost:50051 twitter.TwitterService/DeleteTweet

# ============================================
# OPERACIONES ADICIONALES
# ============================================

# Dar like a un tweet
grpcurl -plaintext -d "{\"id\": 1}" localhost:50051 twitter.TwitterService/LikeTweet

# Retweet
grpcurl -plaintext -d "{\"id\": 2}" localhost:50051 twitter.TwitterService/Retweet

# ============================================
# CASOS DE ERROR
# ============================================

# Intentar obtener un tweet que no existe
grpcurl -plaintext -d "{\"id\": 999}" localhost:50051 twitter.TwitterService/GetTweet

# Intentar crear tweet sin contenido
grpcurl -plaintext -d "{\"username\": \"test\"}" localhost:50051 twitter.TwitterService/CreateTweet

# Intentar crear tweet muy largo (más de 280 caracteres)
grpcurl -plaintext -d "{\"username\": \"test\", \"content\": \"Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit.\"}" localhost:50051 twitter.TwitterService/CreateTweet

# ============================================
# SCRIPT DE PRUEBA COMPLETO
# ============================================

# 1. Crear tweets de ejemplo
echo "Creando tweets..."
grpcurl -plaintext -d "{\"username\": \"alice\", \"content\": \"Hello gRPC World!\"}" localhost:50051 twitter.TwitterService/CreateTweet
grpcurl -plaintext -d "{\"username\": \"bob\", \"content\": \"gRPC is awesome!\"}" localhost:50051 twitter.TwitterService/CreateTweet

# 2. Obtener todos los tweets
echo "Obteniendo todos los tweets..."
grpcurl -plaintext -d "{\"limit\": 0}" localhost:50051 twitter.TwitterService/GetAllTweets

# 3. Dar like al primer tweet
echo "Dando like..."
grpcurl -plaintext -d "{\"id\": 1}" localhost:50051 twitter.TwitterService/LikeTweet

# 4. Verificar el like
echo "Verificando tweet con like..."
grpcurl -plaintext -d "{\"id\": 1}" localhost:50051 twitter.TwitterService/GetTweet
