# BACKEND INTEGRATION CODE
# Add this to your main FastAPI server file

from fastapi import FastAPI, UploadFile, File, WebSocket
from fastapi.staticfiles import StaticFiles
import os

from typing import Optional

# Import all article editor endpoints and models
from article_editor_api import (
    create_article_endpoint,
    get_articles_endpoint,
    get_article_endpoint,
    update_article_endpoint,
    delete_article_endpoint,
    upload_image_endpoint,
    publish_article_endpoint,
    unpublish_article_endpoint,
    websocket_endpoint,
    ArticleCreate,
    ArticleUpdate,
    ArticleResponse
)

# Your existing FastAPI app
app = FastAPI(title="Your Website API")

# Mount static files for image uploads (REQUIRED)
os.makedirs("/app/uploads", exist_ok=True)  # Change path as needed
app.mount("/uploads", StaticFiles(directory="/app/uploads"), name="uploads")

# ARTICLE EDITOR API ROUTES - Add these to your existing routes

# Create new article
@app.post("/api/editor/articles", response_model=dict)
async def create_article(article: ArticleCreate):
    """Create a new article"""
    return await create_article_endpoint(article)

# Get articles with pagination and filtering  
@app.get("/api/editor/articles", response_model=list)
async def get_articles(
    skip: int = 0, 
    limit: int = 20, 
    category: Optional[str] = None
):
    """Get articles with pagination and filtering"""
    return await get_articles_endpoint(skip, limit, category)

# Get single article by ID
@app.get("/api/editor/articles/{article_id}", response_model=dict)
async def get_article(article_id: str):
    """Get single article by ID"""
    return await get_article_endpoint(article_id)

# Update existing article
@app.put("/api/editor/articles/{article_id}", response_model=dict)  
async def update_article(article_id: str, article: ArticleUpdate):
    """Update an existing article"""
    return await update_article_endpoint(article_id, article)

# Delete article
@app.delete("/api/editor/articles/{article_id}")
async def delete_article(article_id: str):
    """Delete an article"""
    return await delete_article_endpoint(article_id)

# Upload images for articles
@app.post("/api/editor/upload")
async def upload_image(file: UploadFile = File(...)):
    """Upload image for articles (hero images, gallery, inline images)"""
    return await upload_image_endpoint(file)

# Publish article (set published_at timestamp)
@app.post("/api/editor/articles/{article_id}/publish")
async def publish_article(article_id: str):
    """Publish an article"""
    return await publish_article_endpoint(article_id)

# Unpublish article (remove published_at timestamp)
@app.post("/api/editor/articles/{article_id}/unpublish")
async def unpublish_article(article_id: str):
    """Unpublish an article"""
    return await unpublish_article_endpoint(article_id)

# WebSocket endpoint for real-time collaboration
@app.websocket("/ws/editor")
async def websocket_editor(websocket: WebSocket):
    """WebSocket endpoint for real-time editor updates"""
    await websocket_endpoint(websocket)

# OPTIONAL: Authentication middleware (if you want to restrict access)
"""
from your_auth_module import get_current_user

# Add authentication to editor routes:
@app.post("/api/editor/articles")
async def create_article(
    article: ArticleCreate,
    current_user = Depends(get_current_user)  # Requires authentication
):
    return await create_article_endpoint(article)
"""

print("✅ Article Editor API routes integrated successfully!")
print("📁 Make sure /uploads directory exists and is writable")
print("🌐 Editor will be available at: /editor")
print("📝 New articles at: /editor/new")
print("✏️  Edit articles at: /editor/{article_id}")