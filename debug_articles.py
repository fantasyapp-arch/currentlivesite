#!/usr/bin/env python3
"""
Debug script to check article IDs in database
"""

from pymongo import MongoClient
from bson import ObjectId
import os
from dotenv import load_dotenv

load_dotenv()

# Database connection
mongo_url = os.getenv("MONGO_URL", "mongodb://localhost:27017/just_urbane")
client = MongoClient(mongo_url)
db = client.just_urbane

print("🔍 Checking articles in database...")

# Get first few articles
articles = list(db.articles.find().limit(3))

for i, article in enumerate(articles, 1):
    print(f"\nArticle {i}:")
    print(f"  _id: {article.get('_id')} (type: {type(article.get('_id'))})")
    print(f"  id: {article.get('id', 'NOT SET')}")
    print(f"  title: {article.get('title', 'NO TITLE')}")
    print(f"  slug: {article.get('slug', 'NO SLUG')}")

print("\n🔍 Testing article retrieval by different methods...")

# Test retrieval by _id (ObjectId)
if articles:
    first_article = articles[0]
    object_id = first_article["_id"]
    
    print(f"\n1. Searching by ObjectId: {object_id}")
    found = db.articles.find_one({"_id": object_id})
    print(f"   Found: {found is not None}")
    
    # Test retrieval by string version of _id
    string_id = str(object_id)
    print(f"\n2. Searching by string ID: {string_id}")
    found = db.articles.find_one({"_id": string_id})
    print(f"   Found: {found is not None}")
    
    # Test retrieval by custom id field
    custom_id = first_article.get("id")
    if custom_id:
        print(f"\n3. Searching by custom id field: {custom_id}")
        found = db.articles.find_one({"id": custom_id})
        print(f"   Found: {found is not None}")
    
    # Test retrieval by slug
    slug = first_article.get("slug")
    if slug:
        print(f"\n4. Searching by slug: {slug}")
        found = db.articles.find_one({"slug": slug})
        print(f"   Found: {found is not None}")

client.close()