# Just Urbane Article Editor - Complete Integration Guide

## 🚀 Overview

This is a complete real-time article editor system for Just Urbane magazine. It provides:

- **Professional Dashboard**: Article management with statistics and filtering
- **Rich Text Editor**: Full-featured content creation with TinyMCE
- **Image Management**: Hero images, galleries with automatic optimization
- **Real-time Collaboration**: WebSocket support for multiple editors
- **Publishing Workflow**: Draft → Review → Publish system
- **Category Management**: 9 GQ-style categories with subcategories
- **Tag System**: Dynamic article tagging
- **Responsive Design**: Works on desktop and mobile

## 📋 Prerequisites

### Backend Requirements
- Python 3.8+
- FastAPI
- MongoDB
- Motor (async MongoDB driver)
- PIL (Python Imaging Library)
- aiofiles

### Frontend Requirements
- React 18+
- React Router v6
- Tailwind CSS
- Framer Motion
- Lucide React Icons
- TinyMCE (CDN)

## 🛠 Installation Steps

### 1. Backend Setup

#### Install Dependencies
```bash
pip install fastapi motor pymongo pillow aiofiles python-multipart uvicorn
```

#### Environment Variables (.env)
```env
MONGO_URL=mongodb://localhost:27017/your_database_name
```

#### Backend Files Structure
```
backend/
├── article_editor_api.py       # Article editor API endpoints
├── server.py                   # Main FastAPI server (integrate editor routes)
└── uploads/                    # Image upload directory
```

### 2. Frontend Setup

#### Install Dependencies
```bash
npm install react-router-dom framer-motion lucide-react
# or
yarn add react-router-dom framer-motion lucide-react
```

#### Frontend Files Structure
```
src/
├── components/
│   └── editor/
│       ├── ArticleEditor.js        # Main editor component
│       └── RichTextEditor.js       # TinyMCE wrapper
├── pages/
│   ├── EditorDashboardPage.js      # Dashboard page
│   └── ArticleEditorPage.js        # Editor page wrapper
├── hooks/
│   └── useArticleEditor.js         # Editor logic hook
└── App.js                          # Add editor routes
```

## 🔧 Integration Instructions

### Step 1: Backend Integration

#### Add to your main FastAPI server:

```python
# Import article editor endpoints
from article_editor_api import (
    create_article_endpoint,
    get_articles_endpoint,
    get_article_endpoint,
    update_article_endpoint,
    delete_article_endpoint,
    upload_image_endpoint,
    publish_article_endpoint,
    unpublish_article_endpoint,
    websocket_endpoint
)

# Mount static files for uploads
import os
from fastapi.staticfiles import StaticFiles

os.makedirs("/path/to/uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="/path/to/uploads"), name="uploads")

# Add editor routes
@app.post("/api/editor/articles")
async def create_article(article: ArticleCreate):
    return await create_article_endpoint(article)

@app.get("/api/editor/articles")
async def get_articles(skip: int = 0, limit: int = 20, category: Optional[str] = None):
    return await get_articles_endpoint(skip, limit, category)

@app.get("/api/editor/articles/{article_id}")
async def get_article(article_id: str):
    return await get_article_endpoint(article_id)

@app.put("/api/editor/articles/{article_id}")
async def update_article(article_id: str, article: ArticleUpdate):
    return await update_article_endpoint(article_id, article)

@app.delete("/api/editor/articles/{article_id}")
async def delete_article(article_id: str):
    return await delete_article_endpoint(article_id)

@app.post("/api/editor/upload")
async def upload_image(file: UploadFile = File(...)):
    return await upload_image_endpoint(file)

@app.post("/api/editor/articles/{article_id}/publish")
async def publish_article(article_id: str):
    return await publish_article_endpoint(article_id)

@app.post("/api/editor/articles/{article_id}/unpublish")
async def unpublish_article(article_id: str):
    return await unpublish_article_endpoint(article_id)

@app.websocket("/ws/editor")
async def websocket_editor(websocket: WebSocket):
    await websocket_endpoint(websocket)
```

### Step 2: Frontend Integration

#### Add routes to your React App.js:

```javascript
import ArticleEditorPage from './pages/ArticleEditorPage';
import EditorDashboardPage from './pages/EditorDashboardPage';

// Add to your router configuration:
const router = createBrowserRouter([
  {
    path: "/",
    element: <Layout />,
    children: [
      // ... your existing routes
      { path: "editor", element: <EditorDashboardPage /> },
      { path: "editor/:articleId", element: <ArticleEditorPage /> },
    ]
  }
]);
```

#### Add navigation link to your header:

```javascript
<Link
  to="/editor"
  className="text-orange-600 hover:text-orange-700 font-medium text-sm uppercase tracking-wide transition-colors"
>
  EDITOR
</Link>
```

### Step 3: Environment Configuration

#### Frontend .env:
```env
REACT_APP_BACKEND_URL=https://yourdomain.com
```

#### Backend .env:
```env
MONGO_URL=mongodb://localhost:27017/your_database_name
```

## 📁 Complete File Listing

### Backend Files

1. **article_editor_api.py** - Complete article editor API
2. **Integration code for server.py** - Routes to add to your main server

### Frontend Files

1. **components/editor/ArticleEditor.js** - Main editor component
2. **components/editor/RichTextEditor.js** - TinyMCE wrapper
3. **pages/EditorDashboardPage.js** - Dashboard with article listing
4. **pages/ArticleEditorPage.js** - Editor page wrapper
5. **hooks/useArticleEditor.js** - Editor logic and state management

## 🎯 Key Features

### Dashboard Features
- **Article Statistics**: Total, published, drafts, featured counts
- **Search & Filter**: Real-time search by title/author, category filtering
- **Article Management**: Edit, view, publish/unpublish, delete actions
- **Status Badges**: Visual indicators for article status
- **Responsive Grid**: Works on all screen sizes

### Editor Features
- **Rich Text Editing**: TinyMCE with full formatting toolbar
- **Image Management**: 
  - Hero image upload with preview
  - Gallery management with multiple images
  - Automatic image optimization (1920px max width, 85% quality)
- **Article Metadata**:
  - Title with auto-generated slug
  - Category/subcategory selection (9 GQ-style categories)
  - Author information
  - Tags with add/remove functionality
  - Article flags (featured, trending, premium, sponsored)
- **Publishing Workflow**:
  - Save as draft
  - Preview mode
  - One-click publishing
  - Auto-save every 30 seconds
- **Real-time Features**:
  - WebSocket collaboration
  - Save status indicators
  - External update notifications

### Technical Features
- **Backend**: Async FastAPI with MongoDB Motor driver
- **Image Optimization**: Automatic resizing and compression
- **UUID-based IDs**: No MongoDB ObjectId serialization issues
- **Error Handling**: Comprehensive error messages and validation
- **Performance**: Efficient pagination and filtering

## 🔒 Security Considerations

### Authentication (Optional)
If you want to restrict editor access, add authentication middleware:

```python
from fastapi import Depends
from your_auth import get_current_user

@app.post("/api/editor/articles")
async def create_article(
    article: ArticleCreate,
    current_user=Depends(get_current_user)  # Add auth dependency
):
    return await create_article_endpoint(article)
```

### File Upload Security
- File type validation (images only)
- File size limits (10MB max)
- Automatic image optimization
- Unique filename generation

## 🚀 Deployment Notes

### Production Setup
1. **Static Files**: Ensure `/uploads` directory is properly served
2. **Database**: Set up MongoDB with proper indexes
3. **Environment**: Configure production URLs in environment variables
4. **SSL**: Ensure HTTPS for WebSocket connections
5. **CDN**: Consider CDN for uploaded images

### Performance Optimization
- **Image Optimization**: Automatic resizing and compression
- **Database Indexes**: Add indexes on frequently queried fields
- **Pagination**: Built-in pagination for article listing
- **Caching**: Consider Redis for session management

## 🔧 Customization

### Categories
Modify categories in `ArticleEditor.js`:
```javascript
const categories = [
  { value: 'fashion', label: 'Fashion', subcategories: ['men', 'women', 'luxury'] },
  // Add your categories here
];
```

### Styling
- Uses Tailwind CSS classes
- Fully customizable colors and layout
- Responsive design built-in

### TinyMCE Configuration
Customize editor toolbar and plugins in `RichTextEditor.js`

## 📞 Support

For integration support:
1. Ensure all dependencies are installed
2. Check environment variable configuration
3. Verify MongoDB connection
4. Test API endpoints with curl/Postman
5. Check browser console for frontend errors

## 🎉 Success Metrics

After integration, you should have:
- ✅ Editor dashboard accessible at `/editor`
- ✅ Article creation at `/editor/new`
- ✅ Article editing at `/editor/{id}`
- ✅ Image upload functionality
- ✅ Publishing workflow
- ✅ Real-time collaboration
- ✅ Professional magazine-quality interface

Your content team can now create, edit, and publish articles with a professional editor that rivals platforms like GQ, Vogue, and other major magazine websites.