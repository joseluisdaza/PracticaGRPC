"""
Database module for managing tweets storage using SQLite
"""
import sqlite3
from datetime import datetime
from typing import List, Optional, Tuple
import config


class TweetDatabase:
    """Manages SQLite database operations for tweets"""
    
    def __init__(self, db_name: str = config.DATABASE_NAME):
        self.db_name = db_name
        self.init_db()
    
    def get_connection(self) -> sqlite3.Connection:
        """Create and return a database connection"""
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_db(self):
        """Initialize the database and create tables if they don't exist"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tweets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                likes INTEGER DEFAULT 0,
                retweets INTEGER DEFAULT 0
            )
        ''')
        
        conn.commit()
        conn.close()
        print(f"Database initialized: {self.db_name}")
    
    def create_tweet(self, username: str, content: str) -> Optional[Tuple]:
        """Create a new tweet and return it"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        created_at = datetime.now().isoformat()
        
        try:
            cursor.execute(
                'INSERT INTO tweets (username, content, created_at, likes, retweets) VALUES (?, ?, ?, 0, 0)',
                (username, content, created_at)
            )
            conn.commit()
            tweet_id = cursor.lastrowid
            
            # Retrieve the created tweet
            cursor.execute('SELECT * FROM tweets WHERE id = ?', (tweet_id,))
            tweet = cursor.fetchone()
            conn.close()
            return tweet
        except Exception as e:
            conn.close()
            print(f"Error creating tweet: {e}")
            return None
    
    def get_tweet(self, tweet_id: int) -> Optional[Tuple]:
        """Get a tweet by ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM tweets WHERE id = ?', (tweet_id,))
        tweet = cursor.fetchone()
        conn.close()
        
        return tweet
    
    def get_all_tweets(self, limit: int = 0) -> List[Tuple]:
        """Get all tweets, optionally limited"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if limit > 0:
            cursor.execute('SELECT * FROM tweets ORDER BY created_at DESC LIMIT ?', (limit,))
        else:
            cursor.execute('SELECT * FROM tweets ORDER BY created_at DESC')
        
        tweets = cursor.fetchall()
        conn.close()
        
        return tweets
    
    def update_tweet(self, tweet_id: int, content: str) -> Optional[Tuple]:
        """Update a tweet's content"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                'UPDATE tweets SET content = ? WHERE id = ?',
                (content, tweet_id)
            )
            conn.commit()
            
            if cursor.rowcount == 0:
                conn.close()
                return None
            
            # Retrieve the updated tweet
            cursor.execute('SELECT * FROM tweets WHERE id = ?', (tweet_id,))
            tweet = cursor.fetchone()
            conn.close()
            return tweet
        except Exception as e:
            conn.close()
            print(f"Error updating tweet: {e}")
            return None
    
    def delete_tweet(self, tweet_id: int) -> bool:
        """Delete a tweet by ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM tweets WHERE id = ?', (tweet_id,))
            conn.commit()
            success = cursor.rowcount > 0
            conn.close()
            return success
        except Exception as e:
            conn.close()
            print(f"Error deleting tweet: {e}")
            return False
    
    def like_tweet(self, tweet_id: int) -> Optional[Tuple]:
        """Increment likes for a tweet"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                'UPDATE tweets SET likes = likes + 1 WHERE id = ?',
                (tweet_id,)
            )
            conn.commit()
            
            if cursor.rowcount == 0:
                conn.close()
                return None
            
            cursor.execute('SELECT * FROM tweets WHERE id = ?', (tweet_id,))
            tweet = cursor.fetchone()
            conn.close()
            return tweet
        except Exception as e:
            conn.close()
            print(f"Error liking tweet: {e}")
            return None
    
    def retweet(self, tweet_id: int) -> Optional[Tuple]:
        """Increment retweets for a tweet"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                'UPDATE tweets SET retweets = retweets + 1 WHERE id = ?',
                (tweet_id,)
            )
            conn.commit()
            
            if cursor.rowcount == 0:
                conn.close()
                return None
            
            cursor.execute('SELECT * FROM tweets WHERE id = ?', (tweet_id,))
            tweet = cursor.fetchone()
            conn.close()
            return tweet
        except Exception as e:
            conn.close()
            print(f"Error retweeting: {e}")
            return None
    
    def get_tweets_by_user(self, username: str) -> List[Tuple]:
        """Get all tweets by a specific user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            'SELECT * FROM tweets WHERE username = ? ORDER BY created_at DESC',
            (username,)
        )
        tweets = cursor.fetchall()
        conn.close()
        
        return tweets
