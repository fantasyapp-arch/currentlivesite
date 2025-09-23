#!/usr/bin/env python3
"""
Complete Article Editor API - Real-time article management system
Handles CRUD operations, image uploads, and real-time publishing
"""
import os
import sys
import uuid
import asyncio
from datetime import datetime, timezone
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Depends, UploadFile, File, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from motor.motor_asyncio import AsyncIOMotorClient
import aiofiles
import json
import logging
from PIL import Image
import shutil

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# MongoDB connection
mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017/just_urbane')
client = AsyncIOMotorClient(mongo_url)
db = client.just_urbane

# Pydantic models for article editor
class ArticleCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    slug: str = Field(..., min_length=1, max_length=200)
    dek: str = Field(..., max_length=500)
    body: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1)
    subcategory: str = Field(..., min_length=1)
    tags: List[str] = Field(default_factory=list)
    author_name: str = Field(..., min_length=1)
    author_id: str = Field(..., min_length=1)
    hero_image: Optional[str] = None
    gallery: List[str] = Field(default_factory=list)
    is_premium: bool = False
    is_featured: bool = False
    is_trending: bool = False
    is_sponsored: bool = False
    reading_time: Optional[int] = None
    published_at: Optional[str] = None

class ArticleUpdate(BaseModel):
    title: Optional[str] = None
    slug: Optional[str] = None
    dek: Optional[str] = None
    body: Optional[str] = None
    category: Optional[str] = None
    subcategory: Optional[str] = None
    tags: Optional[List[str]] = None
    author_name: Optional[str] = None
    author_id: Optional[str] = None
    hero_image: Optional[str] = None
    gallery: Optional[List[str]] = None
    is_premium: Optional[bool] = None
    is_featured: Optional[bool] = None
    is_trending: Optional[bool] = None
    is_sponsored: Optional[bool] = None
    reading_time: Optional[int] = None
    published_at: Optional[str] = None

class ArticleResponse(BaseModel):
    _id: str
    title: str
    slug: str
    dek: str
    body: str
    category: str
    subcategory: str
    tags: List[str]
    author_name: str
    author_id: str
    hero_image: Optional[str]
    gallery: List[str]
    is_premium: bool
    is_featured: bool
    is_trending: bool
    is_sponsored: bool
    reading_time: Optional[int]
    published_at: Optional[str]
    created_at: str
    updated_at: str
    view_count: int
    views: int

# WebSocket connection manager for real-time updates
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except Exception as e:
                logger.error(f"Error broadcasting message: {e}")
                self.active_connections.remove(connection)

manager = ConnectionManager()

# Utility functions
def calculate_reading_time(text: str) -> int:
    """Calculate reading time based on word count (average 200 words per minute)"""
    word_count = len(text.split())
    reading_time = max(1, round(word_count / 200))
    return reading_time

def generate_slug(title: str) -> str:
    """Generate URL-friendly slug from title"""
    import re
    slug = title.lower()
    slug = re.sub(r'[^\w\s-]', '', slug)
    slug = re.sub(r'[-\s]+', '-', slug)
    return slug.strip('-')

async def save_uploaded_file(file: UploadFile, upload_dir: str = "/app/uploads") -> str:
    """Save uploaded file and return the file path"""
    # Create upload directory if it doesn't exist
    os.makedirs(upload_dir, exist_ok=True)
    
    # Generate unique filename
    file_extension = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(upload_dir, unique_filename)
    
    # Save file
    async with aiofiles.open(file_path, 'wb') as f:
        content = await file.read()
        await f.write(content)
    
    # If it's an image, create optimized version
    if file.content_type and file.content_type.startswith('image/'):
        try:
            # Open and optimize image
            with Image.open(file_path) as img:
                # Convert to RGB if necessary
                if img.mode in ('RGBA', 'LA', 'P'):
                    img = img.convert('RGB')
                
                # Resize if too large (max 1920px width)
                if img.width > 1920:
                    ratio = 1920 / img.width
                    new_height = int(img.height * ratio)
                    img = img.resize((1920, new_height), Image.Resampling.LANCZOS)
                
                # Save optimized version
                img.save(file_path, 'JPEG', quality=85, optimize=True)
        except Exception as e:
            logger.error(f"Error optimizing image {file_path}: {e}")
    
    # Return web-accessible URL
    return f"/uploads/{unique_filename}"

# API Routes
async def create_article_endpoint(article: ArticleCreate):
    """Create a new article"""
    try:
        # Generate slug if not provided
        if not article.slug:
            article.slug = generate_slug(article.title)
        
        # Calculate reading time if not provided
        if not article.reading_time:
            article.reading_time = calculate_reading_time(article.body)
        
        # Create article document
        article_doc = {
            "_id": str(uuid.uuid4()),
            **article.dict(),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "view_count": 0,
            "views": 0
        }
        
        # Insert into database
        result = await db.articles.insert_one(article_doc)
        
        if result.inserted_id:
            # Broadcast real-time update
            await manager.broadcast(json.dumps({
                "type": "article_created",
                "article": article_doc
            }))
            
            # Return the article with proper ID field
            return article_doc
        else:
            raise HTTPException(status_code=500, detail="Failed to create article")
    
    except Exception as e:
        logger.error(f"Error creating article: {e}")
        raise HTTPException(status_code=500, detail=str(e))

async def get_articles_endpoint(skip: int = 0, limit: int = 20, category: Optional[str] = None):
    """Get articles with pagination and filtering"""
    try:
        filter_query = {}
        if category:
            filter_query["category"] = category
        
        articles = await db.articles.find(filter_query).skip(skip).limit(limit).sort("created_at", -1).to_list(length=None)
        return [ArticleResponse(**article) for article in articles]
    
    except Exception as e:
        logger.error(f"Error fetching articles: {e}")
        raise HTTPException(status_code=500, detail=str(e))

async def get_article_endpoint(article_id: str):
    """Get single article by ID"""
    try:
        article = await db.articles.find_one({"_id": article_id})
        if not article:
            raise HTTPException(status_code=404, detail="Article not found")
        
        return ArticleResponse(**article)
    
    except Exception as e:
        logger.error(f"Error fetching article {article_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

async def update_article_endpoint(article_id: str, article_update: ArticleUpdate):
    """Update an existing article"""
    try:
        # Get current article
        current_article = await db.articles.find_one({"_id": article_id})
        if not current_article:
            raise HTTPException(status_code=404, detail="Article not found")
        
        # Prepare update data
        update_data = {k: v for k, v in article_update.dict().items() if v is not None}
        update_data["updated_at"] = datetime.now(timezone.utc).isoformat()
        
        # Recalculate reading time if body is updated
        if "body" in update_data:
            update_data["reading_time"] = calculate_reading_time(update_data["body"])
        
        # Update article
        result = await db.articles.update_one(
            {"_id": article_id},
            {"$set": update_data}
        )
        
        if result.modified_count > 0:
            # Get updated article
            updated_article = await db.articles.find_one({"_id": article_id})
            
            # Broadcast real-time update
            await manager.broadcast(json.dumps({
                "type": "article_updated",
                "article": updated_article
            }))
            
            return ArticleResponse(**updated_article)
        else:
            raise HTTPException(status_code=500, detail="Failed to update article")
    
    except Exception as e:
        logger.error(f"Error updating article {article_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

async def delete_article_endpoint(article_id: str):
    """Delete an article"""
    try:
        result = await db.articles.delete_one({"_id": article_id})
        
        if result.deleted_count > 0:
            # Broadcast real-time update
            await manager.broadcast(json.dumps({
                "type": "article_deleted",
                "article_id": article_id
            }))
            
            return {"message": "Article deleted successfully"}
        else:
            raise HTTPException(status_code=404, detail="Article not found")
    
    except Exception as e:
        logger.error(f"Error deleting article {article_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

async def upload_image_endpoint(file: UploadFile = File(...)):
    """Upload image for articles"""
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="Only image files are allowed")
        
        # Validate file size (max 10MB)
        if file.size and file.size > 10 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="File size too large (max 10MB)")
        
        # Save file
        file_url = await save_uploaded_file(file)
        
        return {"url": file_url, "message": "Image uploaded successfully"}
    
    except Exception as e:
        logger.error(f"Error uploading image: {e}")
        raise HTTPException(status_code=500, detail=str(e))

async def publish_article_endpoint(article_id: str):
    """Publish an article (set published_at to current time)"""
    try:
        current_time = datetime.now(timezone.utc).isoformat()
        
        result = await db.articles.update_one(
            {"_id": article_id},
            {"$set": {
                "published_at": current_time,
                "updated_at": current_time
            }}
        )
        
        if result.modified_count > 0:
            # Get updated article
            updated_article = await db.articles.find_one({"_id": article_id})
            
            # Broadcast real-time update
            await manager.broadcast(json.dumps({
                "type": "article_published",
                "article": updated_article
            }))
            
            return {"message": "Article published successfully", "published_at": current_time}
        else:
            raise HTTPException(status_code=404, detail="Article not found")
    
    except Exception as e:
        logger.error(f"Error publishing article {article_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

async def unpublish_article_endpoint(article_id: str):
    """Unpublish an article (remove published_at)"""
    try:
        result = await db.articles.update_one(
            {"_id": article_id},
            {"$unset": {"published_at": ""}, "$set": {"updated_at": datetime.now(timezone.utc).isoformat()}}
        )
        
        if result.modified_count > 0:
            # Get updated article
            updated_article = await db.articles.find_one({"_id": article_id})
            
            # Broadcast real-time update
            await manager.broadcast(json.dumps({
                "type": "article_unpublished",
                "article": updated_article
            }))
            
            return {"message": "Article unpublished successfully"}
        else:
            raise HTTPException(status_code=404, detail="Article not found")
    
    except Exception as e:
        logger.error(f"Error unpublishing article {article_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# WebSocket endpoint for real-time updates
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            # Echo back any messages (can be extended for more complex real-time features)
            await manager.send_personal_message(f"Message received: {data}", websocket)
    except WebSocketDisconnect:
        manager.disconnect(websocket)

# Export all endpoints for integration
__all__ = [
    'create_article_endpoint',
    'get_articles_endpoint', 
    'get_article_endpoint',
    'update_article_endpoint',
    'delete_article_endpoint',
    'upload_image_endpoint',
    'publish_article_endpoint',
    'unpublish_article_endpoint',
    'websocket_endpoint',
    'ArticleCreate',
    'ArticleUpdate',
    'ArticleResponse',
    'ConnectionManager',
    'manager'
]