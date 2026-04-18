"""
gRPC Server implementation for Twitter-like service
"""
import grpc
from concurrent import futures
import time

import twitter_pb2
import twitter_pb2_grpc
from database import TweetDatabase
import config


class TwitterServicer(twitter_pb2_grpc.TwitterServiceServicer):
    """Implements the TwitterService"""
    
    def __init__(self):
        self.db = TweetDatabase()
        print("TwitterServicer initialized with database")
    
    def _row_to_tweet(self, row):
        """Convert database row to Tweet message"""
        if row is None:
            return None
        
        return twitter_pb2.Tweet(
            id=row['id'],
            username=row['username'],
            content=row['content'],
            created_at=row['created_at'],
            likes=row['likes'],
            retweets=row['retweets']
        )
    
    def CreateTweet(self, request, context):
        """Create a new tweet"""
        print(f"CreateTweet called: username={request.username}, content={request.content[:50]}...")
        
        if not request.username or not request.content:
            return twitter_pb2.CreateTweetResponse(
                success=False,
                message="Username and content are required"
            )
        
        if len(request.content) > 280:
            return twitter_pb2.CreateTweetResponse(
                success=False,
                message="Tweet content cannot exceed 280 characters"
            )
        
        tweet_row = self.db.create_tweet(request.username, request.content)
        
        if tweet_row:
            tweet = self._row_to_tweet(tweet_row)
            return twitter_pb2.CreateTweetResponse(
                tweet=tweet,
                success=True,
                message="Tweet created successfully"
            )
        else:
            return twitter_pb2.CreateTweetResponse(
                success=False,
                message="Failed to create tweet"
            )
    
    def GetTweet(self, request, context):
        """Get a tweet by ID"""
        print(f"GetTweet called: id={request.id}")
        
        tweet_row = self.db.get_tweet(request.id)
        
        if tweet_row:
            tweet = self._row_to_tweet(tweet_row)
            return twitter_pb2.GetTweetResponse(
                tweet=tweet,
                success=True,
                message="Tweet found"
            )
        else:
            return twitter_pb2.GetTweetResponse(
                success=False,
                message=f"Tweet with id {request.id} not found"
            )
    
    def GetAllTweets(self, request, context):
        """Get all tweets"""
        print(f"GetAllTweets called: limit={request.limit}")
        
        tweet_rows = self.db.get_all_tweets(request.limit)
        tweets = [self._row_to_tweet(row) for row in tweet_rows]
        
        return twitter_pb2.GetAllTweetsResponse(
            tweets=tweets,
            count=len(tweets)
        )
    
    def UpdateTweet(self, request, context):
        """Update a tweet"""
        print(f"UpdateTweet called: id={request.id}, content={request.content[:50]}...")
        
        if not request.content:
            return twitter_pb2.UpdateTweetResponse(
                success=False,
                message="Content is required"
            )
        
        if len(request.content) > 280:
            return twitter_pb2.UpdateTweetResponse(
                success=False,
                message="Tweet content cannot exceed 280 characters"
            )
        
        tweet_row = self.db.update_tweet(request.id, request.content)
        
        if tweet_row:
            tweet = self._row_to_tweet(tweet_row)
            return twitter_pb2.UpdateTweetResponse(
                tweet=tweet,
                success=True,
                message="Tweet updated successfully"
            )
        else:
            return twitter_pb2.UpdateTweetResponse(
                success=False,
                message=f"Tweet with id {request.id} not found"
            )
    
    def DeleteTweet(self, request, context):
        """Delete a tweet"""
        print(f"DeleteTweet called: id={request.id}")
        
        success = self.db.delete_tweet(request.id)
        
        if success:
            return twitter_pb2.DeleteTweetResponse(
                success=True,
                message="Tweet deleted successfully"
            )
        else:
            return twitter_pb2.DeleteTweetResponse(
                success=False,
                message=f"Tweet with id {request.id} not found"
            )
    
    def LikeTweet(self, request, context):
        """Like a tweet"""
        print(f"LikeTweet called: id={request.id}")
        
        tweet_row = self.db.like_tweet(request.id)
        
        if tweet_row:
            tweet = self._row_to_tweet(tweet_row)
            return twitter_pb2.LikeTweetResponse(
                tweet=tweet,
                success=True,
                message="Tweet liked successfully"
            )
        else:
            return twitter_pb2.LikeTweetResponse(
                success=False,
                message=f"Tweet with id {request.id} not found"
            )
    
    def Retweet(self, request, context):
        """Retweet a tweet"""
        print(f"Retweet called: id={request.id}")
        
        tweet_row = self.db.retweet(request.id)
        
        if tweet_row:
            tweet = self._row_to_tweet(tweet_row)
            return twitter_pb2.RetweetResponse(
                tweet=tweet,
                success=True,
                message="Retweeted successfully"
            )
        else:
            return twitter_pb2.RetweetResponse(
                success=False,
                message=f"Tweet with id {request.id} not found"
            )
    
    def GetTweetsByUser(self, request, context):
        """Get tweets by username"""
        print(f"GetTweetsByUser called: username={request.username}")
        
        tweet_rows = self.db.get_tweets_by_user(request.username)
        tweets = [self._row_to_tweet(row) for row in tweet_rows]
        
        return twitter_pb2.GetTweetsByUserResponse(
            tweets=tweets,
            count=len(tweets)
        )


def serve():
    """Start the gRPC server"""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=config.MAX_WORKERS))
    twitter_pb2_grpc.add_TwitterServiceServicer_to_server(TwitterServicer(), server)
    
    server_address = f'{config.GRPC_SERVER_HOST}:{config.GRPC_SERVER_PORT}'
    server.add_insecure_port(server_address)
    
    print(f"Starting gRPC server on {server_address}...")
    server.start()
    print(f"Server is running on {server_address}")
    print("Press Ctrl+C to stop")
    
    try:
        while True:
            time.sleep(86400)  # One day in seconds
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.stop(0)


if __name__ == '__main__':
    serve()
