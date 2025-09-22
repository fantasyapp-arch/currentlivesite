#!/usr/bin/env python3
"""
Script to align the database with the GitHub repository data structure.
This will add missing articles and ensure categories match the repository.
"""
import os
import sys
from datetime import datetime, timezone
import uuid
from pymongo import MongoClient

# Add the backend directory to the path
sys.path.append('/app/backend')

# Get MongoDB URL from environment
mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017/just_urbane')
client = MongoClient(mongo_url)
db = client.just_urbane

def add_missing_articles():
    """Add articles from GitHub repository that are missing from current database"""
    
    # Articles from GitHub repository that we need to add
    missing_articles = [
        {
            "_id": str(uuid.uuid4()),
            "title": "The Art of Double Wristing: Why Two Watches Are Better Than One",
            "slug": "double-wristing-smartwatch-traditional-watch-trend",
            "dek": "In today's digital era, the practice of double wristing—wearing both a smartwatch and traditional timepiece—is becoming the new normal among fashion-forward individuals.",
            "body": """In the world where men are embracing gender fluidity and exhibiting crazy clothes, being spotted sporting a watch in both hands might not seem so weird. Double wristing is more than a style and status statement. In today's digital era, when one single smartwatch provides you all the features, you might wonder what's the use of sporting two watches. Well let me help you understand the relevance of double wristing.

This practice is trending and many icons and celebrities seem to love it. However, it has been observed that many watch sailors were practicing it for decades.

## The Perfect Tech-Art Combination

Drilling this trend may grab people's attention towards you. They might question you for doing the same. But trust me! It will make a lot of sense. Because the smartwatches digital technology will lend you digital access and help you to keep updating yourselves with all latest technology. Traditional watches will give you a perfect vintage look holding up their finest craftsmanship and artisanal creations. This duo of tech-art will make you stand out from the crowd.

## Celebrity Endorsement

If you are a person who keeps an eye on traditional watches or spends time scrolling through the latest updates of watch-selling companies, double wristing might not be so rare for you. It has already been raised as a highlighted topic. Hodinkee was the first company to publish a story on wearing an Apple watch and vintage watch together in 2019.

Double-downing horological masterpieces simultaneously were already normalized in the world of celebrities. Chris Pratt, Billie Eilish, and even the late Princess Diana have already been highlighted in the headlines practicing this trend. Actor Bill Murray was also spotted wearing a double-wristing at the Cannes Film Festival 2022.

## The Future of Wearable Tech

One has to agree with the fact that double wristing has been popular with the advent of smartwatches. Many watch enthusiasts have found a way to combine their luxury timepieces with smartwatches. The digital features of the smartwatches and the spacious artisanship of vintage timepieces are a perfect combo to sport with any outfit.

The moment when you start practising this method of watch wearing, you will realize that smartwatches and traditional watches both are different devices that gives you different experiences. Not all watches are created similarly. Some are really horological pieces that can show the time, but others are technically forward, having a lot of features.

## Why Settle When You Can Make It Double?

I believe this trend is here to stay. The fact that we are in a time where timeless beauty and craftsmanship can be combined with the latest technology is simply mind-boggling. I can't wait for the time when sporting two watches becomes the new normal. Who knows what will happen next? Honestly, it's all just a game of time.

We all were born with two wrists for a good reason. Here is the new trend called 'Double Wristing' - combining smartwatch functionality with conventional watch elegance to enhance your personality in any outfit.""",
            "hero_image": "https://customer-assets.emergentagent.com/job_style-luxury-mag/artifacts/moyhrk7b_shutterstock_2167685257.jpg",
            "gallery": [
                "https://customer-assets.emergentagent.com/job_style-luxury-mag/artifacts/moyhrk7b_shutterstock_2167685257.jpg"
            ],
            "category": "technology",
            "subcategory": "gadgets",
            "tags": [
                "technology",
                "gadgets",
                "smartwatch",
                "wearable tech",
                "fashion tech",
                "watches",
                "style",
                "trends"
            ],
            "author_id": "krishna-mohod",
            "author_name": "Krishna Mohod",
            "is_premium": False,
            "is_featured": False,
            "is_trending": True,
            "is_sponsored": False,
            "reading_time": 4,
            "published_at": "2025-09-05T19:28:13.046890+00:00",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "view_count": 0,
            "views": 5
        }
    ]
    
    print("=== ADDING MISSING ARTICLES FROM GITHUB REPOSITORY ===")
    for article in missing_articles:
        # Check if article already exists
        existing = db.articles.find_one({"slug": article["slug"]})
        if existing:
            print(f"✓ Article '{article['title']}' already exists")
            continue
            
        # Insert the article
        result = db.articles.insert_one(article)
        if result.inserted_id:
            print(f"✓ Added article: '{article['title']}' (Category: {article['category']}/{article['subcategory']})")
        else:
            print(f"✗ Failed to add article: '{article['title']}'")

def verify_categories():
    """Verify that all categories from GitHub repository exist"""
    
    expected_categories = [
        {
            "name": "fashion",
            "display_name": "Fashion",
            "description": "Expert insights on style, elegance, and luxury fashion for modern living",
            "subcategories": ["men", "women", "luxury", "accessories", "trends"]
        },
        {
            "name": "business",
            "display_name": "Business", 
            "description": "Entrepreneurship, leadership insights, and success stories from industry leaders",
            "subcategories": ["entrepreneurship", "leadership", "finance", "startups", "corporate"]
        },
        {
            "name": "technology",
            "display_name": "Technology",
            "description": "Latest gadgets, innovations, and tech trends for the luxury lifestyle",
            "subcategories": ["gadgets", "innovations", "mobile", "reviews", "smart", "ai"]
        },
        {
            "name": "travel",
            "display_name": "Travel",
            "description": "Luxury destinations, exclusive experiences, and premium travel insights", 
            "subcategories": ["destinations", "luxury", "adventure", "resorts", "culture", "guides"]
        },
        {
            "name": "people",
            "display_name": "People",
            "description": "Profiles of influential leaders, entrepreneurs, and changemakers",
            "subcategories": ["leaders", "entrepreneurs", "celebrities", "innovators", "profiles"]
        },
        {
            "name": "food",
            "display_name": "Food",
            "description": "Discover culinary excellence with expert restaurant reviews, chef profiles, recipe guides, and food trends",
            "subcategories": ["chefs", "dining", "drinks", "food review", "recipes"]
        }
    ]
    
    print("\n=== VERIFYING CATEGORIES FROM GITHUB REPOSITORY ===")
    for expected_cat in expected_categories:
        existing = db.categories.find_one({"name": expected_cat["name"]})
        if existing:
            print(f"✓ Category '{expected_cat['name']}' exists")
            # Update subcategories if needed
            if set(existing.get("subcategories", [])) != set(expected_cat["subcategories"]):
                db.categories.update_one(
                    {"name": expected_cat["name"]},
                    {"$set": {"subcategories": expected_cat["subcategories"]}}
                )
                print(f"  → Updated subcategories for '{expected_cat['name']}'")
        else:
            print(f"✗ Category '{expected_cat['name']}' missing - this should exist")

def update_article_data_structure():
    """Update articles to match GitHub repository data structure"""
    print("\n=== UPDATING ARTICLE DATA STRUCTURE ===")
    
    # Ensure all articles have the required fields from GitHub repo
    articles = db.articles.find({})
    updated_count = 0
    
    for article in articles:
        update_fields = {}
        
        # Ensure required fields exist
        if "dek" not in article and "excerpt" in article:
            update_fields["dek"] = article["excerpt"]
        elif "dek" not in article and "body" in article:
            # Create dek from first 200 chars of body
            update_fields["dek"] = article["body"][:200] + "..."
            
        if "author_id" not in article and "author_name" in article:
            # Create author_id from author_name
            author_name = article["author_name"].lower().replace(" ", "-")
            update_fields["author_id"] = author_name
            
        if "gallery" not in article:
            update_fields["gallery"] = []
            
        if "is_premium" not in article:
            update_fields["is_premium"] = article.get("premium", False)
            
        if "is_featured" not in article:
            update_fields["is_featured"] = article.get("featured", False)
            
        if "is_trending" not in article:
            update_fields["is_trending"] = article.get("trending", False)
            
        if "is_sponsored" not in article:
            update_fields["is_sponsored"] = False
            
        if update_fields:
            db.articles.update_one(
                {"_id": article["_id"]},
                {"$set": update_fields}
            )
            updated_count += 1
            print(f"✓ Updated article: '{article.get('title', 'Unknown title')}'")
    
    print(f"Updated {updated_count} articles to match GitHub repository structure")

def main():
    """Main function to align database with GitHub repository"""
    print("ALIGNING DATABASE WITH GITHUB REPOSITORY DATA")
    print("=" * 50)
    
    try:
        # Add missing articles
        add_missing_articles()
        
        # Verify categories 
        verify_categories()
        
        # Update article data structure
        update_article_data_structure()
        
        print("\n" + "=" * 50)
        print("DATABASE ALIGNMENT COMPLETED SUCCESSFULLY!")
        
        # Show final counts
        article_count = db.articles.count_documents({})
        category_count = db.categories.count_documents({})
        print(f"Total articles: {article_count}")
        print(f"Total categories: {category_count}")
        
        # Show articles by category
        print("\nARTICLES BY CATEGORY:")
        pipeline = [
            {"$group": {"_id": "$category", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}}
        ]
        for result in db.articles.aggregate(pipeline):
            print(f"  {result['_id']}: {result['count']} articles")
            
    except Exception as e:
        print(f"Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())