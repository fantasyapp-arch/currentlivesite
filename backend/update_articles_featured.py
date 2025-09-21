#!/usr/bin/env python3

import os
import pymongo
from pymongo import MongoClient

# MongoDB configuration from environment
MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017/just_urbane')

def update_featured_articles():
    """Update some articles to be featured and trending for homepage display"""
    try:
        # Connect to MongoDB
        client = MongoClient(MONGO_URL)
        db = client.just_urbane
        
        print("🔄 Updating articles to be featured and trending...")
        
        # Get all articles
        articles = list(db.articles.find().limit(10))
        
        if not articles:
            print("❌ No articles found in database")
            return False
        
        print(f"📄 Found {len(articles)} articles in database")
        
        # Mark first 4 articles as featured
        featured_count = 0
        for i, article in enumerate(articles[:4]):
            result = db.articles.update_one(
                {'_id': article['_id']},
                {'$set': {'featured': True}}
            )
            if result.modified_count > 0:
                featured_count += 1
                print(f"   ✅ Featured: {article['title']}")
        
        print(f"✅ Updated {featured_count} articles to be featured")
        
        # Mark first 3 articles as trending
        trending_count = 0
        for i, article in enumerate(articles[:3]):
            result = db.articles.update_one(
                {'_id': article['_id']},
                {'$set': {'trending': True}}
            )
            if result.modified_count > 0:
                trending_count += 1
                print(f"   ✅ Trending: {article['title']}")
        
        print(f"✅ Updated {trending_count} articles to be trending")
        
        # Close connection
        client.close()
        print("✅ Database connection closed")
        print("✅ Featured and trending articles updated successfully!")
        
        return True
        
    except Exception as e:
        print(f"❌ Error updating articles: {e}")
        return False

if __name__ == "__main__":
    success = update_featured_articles()
    if success:
        print("🎉 Homepage should now display dynamic content!")
    else:
        print("❌ Failed to update articles")