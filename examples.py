"""
Ejemplos de uso del cliente gRPC de Twitter
Este archivo muestra cómo usar el cliente en tu propio código
"""

from client import TwitterClient

# ============================================
# Ejemplo 1: Uso básico del cliente
# ============================================

def ejemplo_basico():
    """Ejemplo básico de crear y obtener tweets"""
    # Crear instancia del cliente
    client = TwitterClient()
    
    # Crear un tweet
    response = client.create_tweet("jose_dev", "¡Hola gRPC!")
    if response.success:
        print(f"Tweet creado con ID: {response.tweet.id}")
        print(f"Contenido: {response.tweet.content}")
    
    # Obtener el tweet
    response = client.get_tweet(1)
    if response.success:
        tweet = response.tweet
        print(f"Tweet #{tweet.id} por @{tweet.username}: {tweet.content}")
    
    # Cerrar conexión
    client.close()


# ============================================
# Ejemplo 2: CRUD completo
# ============================================

def ejemplo_crud():
    """Ejemplo de todas las operaciones CRUD"""
    client = TwitterClient()
    
    # CREATE
    print("1. CREATE - Creando tweet...")
    response = client.create_tweet("maria_tech", "Aprendiendo gRPC")
    tweet_id = response.tweet.id if response.success else None
    print(f"   Tweet ID: {tweet_id}")
    
    # READ
    print("\n2. READ - Leyendo tweet...")
    response = client.get_tweet(tweet_id)
    if response.success:
        print(f"   Contenido: {response.tweet.content}")
    
    # UPDATE
    print("\n3. UPDATE - Actualizando tweet...")
    response = client.update_tweet(tweet_id, "Aprendiendo gRPC - ACTUALIZADO")
    if response.success:
        print(f"   Nuevo contenido: {response.tweet.content}")
    
    # DELETE
    print("\n4. DELETE - Eliminando tweet...")
    response = client.delete_tweet(tweet_id)
    print(f"   Eliminado: {response.success}")
    
    client.close()


# ============================================
# Ejemplo 3: Operaciones de interacción
# ============================================

def ejemplo_interacciones():
    """Ejemplo de likes y retweets"""
    client = TwitterClient()
    
    # Crear un tweet
    response = client.create_tweet("influencer", "¡Contenido viral! 🚀")
    tweet_id = response.tweet.id
    
    print(f"Tweet creado: ID {tweet_id}")
    print(f"Likes iniciales: {response.tweet.likes}")
    print(f"Retweets iniciales: {response.tweet.retweets}")
    
    # Dar varios likes
    for i in range(5):
        client.like_tweet(tweet_id)
    
    # Dar varios retweets
    for i in range(3):
        client.retweet(tweet_id)
    
    # Ver resultado
    response = client.get_tweet(tweet_id)
    tweet = response.tweet
    print(f"\nDespués de interacciones:")
    print(f"❤️  Likes: {tweet.likes}")
    print(f"🔄 Retweets: {tweet.retweets}")
    
    client.close()


# ============================================
# Ejemplo 4: Filtrar tweets por usuario
# ============================================

def ejemplo_filtro_usuario():
    """Ejemplo de búsqueda de tweets por usuario"""
    client = TwitterClient()
    
    # Crear varios tweets de diferentes usuarios
    client.create_tweet("alice", "Primer tweet de Alice")
    client.create_tweet("bob", "Primer tweet de Bob")
    client.create_tweet("alice", "Segundo tweet de Alice")
    client.create_tweet("alice", "Tercer tweet de Alice")
    client.create_tweet("bob", "Segundo tweet de Bob")
    
    # Obtener tweets de Alice
    response = client.get_tweets_by_user("alice")
    print(f"Tweets de @alice: {response.count}")
    for tweet in response.tweets:
        print(f"  - {tweet.content}")
    
    # Obtener tweets de Bob
    response = client.get_tweets_by_user("bob")
    print(f"\nTweets de @bob: {response.count}")
    for tweet in response.tweets:
        print(f"  - {tweet.content}")
    
    client.close()


# ============================================
# Ejemplo 5: Manejo de errores
# ============================================

def ejemplo_manejo_errores():
    """Ejemplo de manejo de errores"""
    client = TwitterClient()
    
    # Intentar obtener un tweet que no existe
    response = client.get_tweet(9999)
    if not response.success:
        print(f"Error esperado: {response.message}")
    
    # Intentar crear tweet vacío
    response = client.create_tweet("user", "")
    if not response.success:
        print(f"Error esperado: {response.message}")
    
    # Intentar crear tweet muy largo
    long_content = "x" * 300
    response = client.create_tweet("user", long_content)
    if not response.success:
        print(f"Error esperado: {response.message}")
    
    client.close()


# ============================================
# Ejemplo 6: Construir un timeline
# ============================================

def ejemplo_timeline():
    """Ejemplo de crear un timeline de tweets"""
    client = TwitterClient()
    
    # Crear varios tweets
    tweets_data = [
        ("alice", "Buenos días! ☀️"),
        ("bob", "Trabajando en un proyecto nuevo 💻"),
        ("charlie", "¿Alguien quiere café? ☕"),
        ("alice", "Respondiendo emails..."),
        ("bob", "Terminé la feature! 🎉"),
    ]
    
    for username, content in tweets_data:
        client.create_tweet(username, content)
    
    # Obtener timeline (últimos 10 tweets)
    response = client.get_all_tweets(limit=10)
    
    print("\n📱 TIMELINE (Tweets más recientes primero)")
    print("=" * 60)
    for tweet in response.tweets:
        print(f"\n@{tweet.username}")
        print(f"{tweet.content}")
        print(f"❤️  {tweet.likes} | 🔄 {tweet.retweets} | 🕒 {tweet.created_at}")
        print("-" * 60)
    
    client.close()


# ============================================
# Ejemplo 7: Uso en un contexto (context manager)
# ============================================

def ejemplo_context_manager():
    """Ejemplo usando context manager (más limpio)"""
    # Nota: Para esto necesitarías modificar la clase TwitterClient
    # para soportar __enter__ y __exit__
    
    # Por ahora usamos try-finally
    client = TwitterClient()
    try:
        # Hacer operaciones
        response = client.create_tweet("user", "Tweet con manejo correcto de recursos")
        print(f"Tweet creado: {response.success}")
    finally:
        # Siempre cerrar la conexión
        client.close()


# ============================================
# Ejecutar ejemplos
# ============================================

if __name__ == "__main__":
    print("Ejecutando ejemplos de uso del cliente gRPC...")
    print("\n" + "="*60)
    
    # Descomentar el ejemplo que quieras ejecutar:
    
    # ejemplo_basico()
    # ejemplo_crud()
    # ejemplo_interacciones()
    # ejemplo_filtro_usuario()
    # ejemplo_manejo_errores()
    ejemplo_timeline()
    # ejemplo_context_manager()
    
    print("\n" + "="*60)
    print("Ejemplos completados!")
