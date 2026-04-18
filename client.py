"""
gRPC Client for Twitter-like service
"""
import grpc
import twitter_pb2
import twitter_pb2_grpc
import config


class TwitterClient:
    """Client for interacting with TwitterService"""
    
    def __init__(self, host=config.GRPC_SERVER_HOST, port=config.GRPC_SERVER_PORT):
        self.channel = grpc.insecure_channel(f'{host}:{port}')
        self.stub = twitter_pb2_grpc.TwitterServiceStub(self.channel)
        print(f"Connected to gRPC server at {host}:{port}")
    
    def create_tweet(self, username: str, content: str):
        """Create a new tweet"""
        request = twitter_pb2.CreateTweetRequest(
            username=username,
            content=content
        )
        response = self.stub.CreateTweet(request)
        return response
    
    def get_tweet(self, tweet_id: int):
        """Get a tweet by ID"""
        request = twitter_pb2.GetTweetRequest(id=tweet_id)
        response = self.stub.GetTweet(request)
        return response
    
    def get_all_tweets(self, limit: int = 0):
        """Get all tweets"""
        request = twitter_pb2.GetAllTweetsRequest(limit=limit)
        response = self.stub.GetAllTweets(request)
        return response
    
    def update_tweet(self, tweet_id: int, content: str):
        """Update a tweet"""
        request = twitter_pb2.UpdateTweetRequest(
            id=tweet_id,
            content=content
        )
        response = self.stub.UpdateTweet(request)
        return response
    
    def delete_tweet(self, tweet_id: int):
        """Delete a tweet"""
        request = twitter_pb2.DeleteTweetRequest(id=tweet_id)
        response = self.stub.DeleteTweet(request)
        return response
    
    def like_tweet(self, tweet_id: int):
        """Like a tweet"""
        request = twitter_pb2.LikeTweetRequest(id=tweet_id)
        response = self.stub.LikeTweet(request)
        return response
    
    def retweet(self, tweet_id: int):
        """Retweet a tweet"""
        request = twitter_pb2.RetweetRequest(id=tweet_id)
        response = self.stub.Retweet(request)
        return response
    
    def get_tweets_by_user(self, username: str):
        """Get tweets by username"""
        request = twitter_pb2.GetTweetsByUserRequest(username=username)
        response = self.stub.GetTweetsByUser(request)
        return response
    
    def close(self):
        """Close the connection"""
        self.channel.close()


def print_tweet(tweet):
    """Pretty print a tweet"""
    print("\n" + "="*60)
    print(f"ID: {tweet.id}")
    print(f"Usuario: @{tweet.username}")
    print(f"Contenido: {tweet.content}")
    print(f"Fecha: {tweet.created_at}")
    print(f"❤️  {tweet.likes} Likes | 🔄 {tweet.retweets} Retweets")
    print("="*60)


def main():
    """Demo client application"""
    client = TwitterClient()
    
    print("\n" + "="*60)
    print("🐦 TWITTER-LIKE gRPC CLIENT - DEMO")
    print("="*60)
    
    # 1. Create tweets
    print("\n1️⃣  CREANDO TWEETS...")
    response1 = client.create_tweet("jose_dev", "¡Mi primer tweet con gRPC! 🚀")
    if response1.success:
        print(f"✅ {response1.message}")
        print_tweet(response1.tweet)
    
    response2 = client.create_tweet("maria_tech", "Aprendiendo microservicios con Python y gRPC 💻")
    if response2.success:
        print(f"✅ {response2.message}")
        print_tweet(response2.tweet)
    
    response3 = client.create_tweet("jose_dev", "gRPC es increíblemente rápido y eficiente 🔥")
    if response3.success:
        print(f"✅ {response3.message}")
        print_tweet(response3.tweet)
    
    # 2. Get all tweets
    print("\n2️⃣  OBTENIENDO TODOS LOS TWEETS...")
    all_tweets = client.get_all_tweets()
    print(f"Total de tweets: {all_tweets.count}")
    for tweet in all_tweets.tweets:
        print_tweet(tweet)
    
    # 3. Get specific tweet
    print("\n3️⃣  OBTENIENDO TWEET ESPECÍFICO (ID: 1)...")
    response = client.get_tweet(1)
    if response.success:
        print(f"✅ {response.message}")
        print_tweet(response.tweet)
    else:
        print(f"❌ {response.message}")
    
    # 4. Update tweet
    print("\n4️⃣  ACTUALIZANDO TWEET (ID: 1)...")
    response = client.update_tweet(1, "¡Mi primer tweet actualizado con gRPC! 🚀✨")
    if response.success:
        print(f"✅ {response.message}")
        print_tweet(response.tweet)
    else:
        print(f"❌ {response.message}")
    
    # 5. Like tweet
    print("\n5️⃣  DANDO LIKE AL TWEET (ID: 2)...")
    response = client.like_tweet(2)
    if response.success:
        print(f"✅ {response.message}")
        print_tweet(response.tweet)
    else:
        print(f"❌ {response.message}")
    
    # Like it again to see counter increase
    response = client.like_tweet(2)
    if response.success:
        print_tweet(response.tweet)
    
    # 6. Retweet
    print("\n6️⃣  RETWEETEANDO (ID: 3)...")
    response = client.retweet(3)
    if response.success:
        print(f"✅ {response.message}")
        print_tweet(response.tweet)
    else:
        print(f"❌ {response.message}")
    
    # 7. Get tweets by user
    print("\n7️⃣  OBTENIENDO TWEETS DE @jose_dev...")
    response = client.get_tweets_by_user("jose_dev")
    print(f"Total de tweets de @jose_dev: {response.count}")
    for tweet in response.tweets:
        print_tweet(tweet)
    
    # 8. Delete tweet
    print("\n8️⃣  ELIMINANDO TWEET (ID: 3)...")
    response = client.delete_tweet(3)
    if response.success:
        print(f"✅ {response.message}")
    else:
        print(f"❌ {response.message}")
    
    # 9. Verify deletion
    print("\n9️⃣  VERIFICANDO QUE EL TWEET FUE ELIMINADO...")
    all_tweets = client.get_all_tweets()
    print(f"Total de tweets restantes: {all_tweets.count}")
    for tweet in all_tweets.tweets:
        print_tweet(tweet)
    
    print("\n" + "="*60)
    print("✨ DEMO COMPLETADA")
    print("="*60 + "\n")
    
    client.close()


if __name__ == '__main__':
    main()
