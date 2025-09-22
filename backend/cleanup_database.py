#!/usr/bin/env python3
"""
Database Cleanup Script for Just Urbane Magazine
Remove test/dummy articles and keep only real content that matches live website
"""

import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

async def cleanup_articles_database():
    """Clean up the articles database to match live website content"""
    
    # Connect to MongoDB
    MONGO_URL = os.getenv('MONGO_URL', 'mongodb://localhost:27017')
    client = AsyncIOMotorClient(MONGO_URL)
    db = client.justurbane
    articles_collection = db.articles
    
    print("🧹 Starting database cleanup...")
    
    # Get all current articles
    all_articles = await articles_collection.find({}).to_list(length=None)
    print(f"📊 Found {len(all_articles)} total articles in database")
    
    # Define real articles that should be kept (based on live website)
    real_article_slugs = [
        "celini-food-review-mumbai",
        "scottish-leader-whiskey-review", 
        "when-in-france-travel-destinations",
        "sustainable-travel-conscious-guide",
        "perfect-suit-guide-men-corporate-dressing",
        "oscars-2022-best-dressed-fashion-red-carpet",
        "sunseeker-65-sport-luxury-yacht-review",
        "aastha-gill-buzz-queen-bollywood-singer-interview"
    ]
    
    # Find articles to keep
    articles_to_keep = []
    articles_to_remove = []
    
    for article in all_articles:
        slug = article.get("slug", "")
        title = article.get("title", "")
        author = article.get("author_name", "")
        
        # Keep articles that match live website content
        if slug in real_article_slugs:
            articles_to_keep.append(article)
            print(f"✅ Keeping: '{title}' by {author}")
        
        # Also keep articles with these specific authors (real content authors)
        elif author in ["Team Urbane", "Harshit Srinivas", "Amisha Shirgave", "Komal Bhandekar", "Rugved Marathe"]:
            # But only if they have substantial content
            content_length = len(article.get("body", ""))
            if content_length > 800:  # Real articles have substantial content
                articles_to_keep.append(article)
                print(f"✅ Keeping: '{title}' by {author} ({content_length} chars)")
            else:
                articles_to_remove.append(article)
                print(f"❌ Removing: '{title}' by {author} (short content: {content_length} chars)")
        
        # Remove test articles (generic authors, short content)
        else:
            articles_to_remove.append(article)
            print(f"❌ Removing test article: '{title}' by {author}")
    
    print(f"\n📈 Summary:")
    print(f"   Articles to keep: {len(articles_to_keep)}")
    print(f"   Articles to remove: {len(articles_to_remove)}")
    
    # Remove test articles
    if articles_to_remove:
        ids_to_remove = [article["_id"] for article in articles_to_remove]
        result = await articles_collection.delete_many({"_id": {"$in": ids_to_remove}})
        print(f"🗑️  Removed {result.deleted_count} test articles")
    
    # Verify final count
    final_count = await articles_collection.count_documents({})
    print(f"✅ Database cleanup complete! Final article count: {final_count}")
    
    # List remaining articles
    print(f"\n📋 Remaining articles:")
    remaining_articles = await articles_collection.find({}).to_list(length=None)
    for i, article in enumerate(remaining_articles, 1):
        title = article.get("title", "")
        author = article.get("author_name", "")
        category = article.get("category", "")
        print(f"   {i}. '{title}' by {author} ({category})")
    
    client.close()
    return final_count

if __name__ == "__main__":
    asyncio.run(cleanup_articles_database())