"""
Interactive Twitter gRPC Client
Permite interactuar con el servicio de tweets de manera interactiva
"""
import grpc
import twitter_pb2
import twitter_pb2_grpc
import config
from client import TwitterClient, print_tweet


def menu():
    """Muestra el menú principal"""
    print("\n" + "="*60)
    print("🐦 TWITTER gRPC - CLIENTE INTERACTIVO")
    print("="*60)
    print("\n📝 OPERACIONES DISPONIBLES:")
    print("\n  CRUD Básico:")
    print("  1. Crear un tweet")
    print("  2. Ver un tweet por ID")
    print("  3. Ver todos los tweets")
    print("  4. Actualizar un tweet")
    print("  5. Eliminar un tweet")
    print("\n  Operaciones Adicionales:")
    print("  6. Dar like a un tweet")
    print("  7. Retweet")
    print("  8. Ver tweets de un usuario")
    print("\n  Utilidades:")
    print("  9. Ejecutar demo automática")
    print("  0. Salir")
    print("\n" + "="*60)


def create_tweet_interactive(client):
    """Interfaz para crear tweet"""
    print("\n📝 CREAR NUEVO TWEET")
    print("-" * 60)
    username = input("Usuario (@): ").strip()
    content = input("Contenido (máx 280 caracteres): ").strip()
    
    if not username or not content:
        print("❌ Usuario y contenido son requeridos")
        return
    
    response = client.create_tweet(username, content)
    if response.success:
        print(f"\n✅ {response.message}")
        print_tweet(response.tweet)
    else:
        print(f"\n❌ {response.message}")


def get_tweet_interactive(client):
    """Interfaz para obtener tweet por ID"""
    print("\n🔍 BUSCAR TWEET POR ID")
    print("-" * 60)
    try:
        tweet_id = int(input("ID del tweet: ").strip())
        response = client.get_tweet(tweet_id)
        
        if response.success:
            print(f"\n✅ {response.message}")
            print_tweet(response.tweet)
        else:
            print(f"\n❌ {response.message}")
    except ValueError:
        print("❌ ID inválido. Debe ser un número.")


def get_all_tweets_interactive(client):
    """Interfaz para obtener todos los tweets"""
    print("\n📋 TODOS LOS TWEETS")
    print("-" * 60)
    try:
        limit = input("Límite de tweets (Enter para ver todos): ").strip()
        limit = int(limit) if limit else 0
        
        response = client.get_all_tweets(limit)
        print(f"\n📊 Total de tweets: {response.count}")
        
        if response.count == 0:
            print("\n⚠️  No hay tweets disponibles")
        else:
            for tweet in response.tweets:
                print_tweet(tweet)
    except ValueError:
        print("❌ Límite inválido. Debe ser un número.")


def update_tweet_interactive(client):
    """Interfaz para actualizar tweet"""
    print("\n✏️  ACTUALIZAR TWEET")
    print("-" * 60)
    try:
        tweet_id = int(input("ID del tweet a actualizar: ").strip())
        new_content = input("Nuevo contenido (máx 280 caracteres): ").strip()
        
        if not new_content:
            print("❌ El contenido no puede estar vacío")
            return
        
        response = client.update_tweet(tweet_id, new_content)
        
        if response.success:
            print(f"\n✅ {response.message}")
            print_tweet(response.tweet)
        else:
            print(f"\n❌ {response.message}")
    except ValueError:
        print("❌ ID inválido. Debe ser un número.")


def delete_tweet_interactive(client):
    """Interfaz para eliminar tweet"""
    print("\n🗑️  ELIMINAR TWEET")
    print("-" * 60)
    try:
        tweet_id = int(input("ID del tweet a eliminar: ").strip())
        confirm = input(f"¿Seguro que deseas eliminar el tweet {tweet_id}? (s/n): ").strip().lower()
        
        if confirm != 's':
            print("❌ Operación cancelada")
            return
        
        response = client.delete_tweet(tweet_id)
        
        if response.success:
            print(f"\n✅ {response.message}")
        else:
            print(f"\n❌ {response.message}")
    except ValueError:
        print("❌ ID inválido. Debe ser un número.")


def like_tweet_interactive(client):
    """Interfaz para dar like"""
    print("\n❤️  DAR LIKE")
    print("-" * 60)
    try:
        tweet_id = int(input("ID del tweet: ").strip())
        response = client.like_tweet(tweet_id)
        
        if response.success:
            print(f"\n✅ {response.message}")
            print_tweet(response.tweet)
        else:
            print(f"\n❌ {response.message}")
    except ValueError:
        print("❌ ID inválido. Debe ser un número.")


def retweet_interactive(client):
    """Interfaz para retweet"""
    print("\n🔄 RETWEET")
    print("-" * 60)
    try:
        tweet_id = int(input("ID del tweet: ").strip())
        response = client.retweet(tweet_id)
        
        if response.success:
            print(f"\n✅ {response.message}")
            print_tweet(response.tweet)
        else:
            print(f"\n❌ {response.message}")
    except ValueError:
        print("❌ ID inválido. Debe ser un número.")


def get_tweets_by_user_interactive(client):
    """Interfaz para obtener tweets por usuario"""
    print("\n👤 TWEETS POR USUARIO")
    print("-" * 60)
    username = input("Nombre de usuario (@): ").strip()
    
    if not username:
        print("❌ El nombre de usuario es requerido")
        return
    
    response = client.get_tweets_by_user(username)
    print(f"\n📊 Total de tweets de @{username}: {response.count}")
    
    if response.count == 0:
        print(f"\n⚠️  @{username} no tiene tweets")
    else:
        for tweet in response.tweets:
            print_tweet(tweet)


def run_demo(client):
    """Ejecuta una demostración automática"""
    print("\n🎬 EJECUTANDO DEMO AUTOMÁTICA...")
    print("-" * 60)
    
    # Importar la función main del cliente original
    from client import main
    main()


def main_interactive():
    """Función principal del cliente interactivo"""
    try:
        client = TwitterClient()
        
        operations = {
            '1': create_tweet_interactive,
            '2': get_tweet_interactive,
            '3': get_all_tweets_interactive,
            '4': update_tweet_interactive,
            '5': delete_tweet_interactive,
            '6': like_tweet_interactive,
            '7': retweet_interactive,
            '8': get_tweets_by_user_interactive,
            '9': run_demo
        }
        
        while True:
            menu()
            choice = input("\n👉 Selecciona una opción: ").strip()
            
            if choice == '0':
                print("\n👋 ¡Hasta luego!")
                break
            elif choice in operations:
                try:
                    operations[choice](client)
                except grpc.RpcError as e:
                    print(f"\n❌ Error de conexión: {e.details()}")
                    print("Asegúrate de que el servidor esté ejecutándose en localhost:50051")
                except Exception as e:
                    print(f"\n❌ Error: {str(e)}")
            else:
                print("\n❌ Opción inválida. Por favor selecciona una opción válida.")
            
            input("\n⏎ Presiona Enter para continuar...")
        
        client.close()
        
    except grpc.RpcError:
        print("\n❌ No se pudo conectar al servidor gRPC")
        print("Asegúrate de que el servidor esté ejecutándose:")
        print("  python server.py")
    except KeyboardInterrupt:
        print("\n\n👋 ¡Hasta luego!")


if __name__ == '__main__':
    main_interactive()
