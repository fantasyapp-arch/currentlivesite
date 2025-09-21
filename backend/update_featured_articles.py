#!/usr/bin/env python3

import os
import sys
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime

# MongoDB configuration
MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017/just_urbane')

async def update_featured_articles():
    """Update some articles to be featured and trending for homepage display"""
    try:
        # Connect to MongoDB
        client = AsyncIOMotorClient(MONGO_URL)
        db = client.urbane_magazine
        
        print("🔄 Updating articles to be featured and trending...")
        
        # Get some articles to mark as featured
        articles = await db.articles.find().to_list(length=10)
        
        if not articles:
            print("❌ No articles found in database")
            return
        
        # Mark first 4 articles as featured
        featured_updates = []
        for i, article in enumerate(articles[:4]):
            featured_updates.append({
                'id': article['id'],
                'title': article['title']
            })
            
            await db.articles.update_one(
                {'id': article['id']},
                {'$set': {'featured': True}}
            )
        
        print(f"✅ Updated {len(featured_updates)} articles to be featured:")
        for article in featured_updates:
            print(f"   - {article['title']}")
        
        # Mark first 3 articles as trending
        trending_updates = []
        for i, article in enumerate(articles[:3]):
            trending_updates.append({
                'id': article['id'],
                'title': article['title']
            })
            
            await db.articles.update_one(
                {'id': article['id']},
                {'$set': {'trending': True}}
            )
        
        print(f"✅ Updated {len(trending_updates)} articles to be trending:")
        for article in trending_updates:
            print(f"   - {article['title']}")
        
        # Close connection
        client.close()
        print("✅ Database connection closed")
        print("✅ Featured and trending articles updated successfully!")
        
    except Exception as e:
        print(f"❌ Error updating articles: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = asyncio.run(update_featured_articles())
    if not success:
        sys.exit(1)