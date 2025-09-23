# Just Urbane Article Editor - Quick Start Guide

## 🚀 Quick Integration (5 Steps)

### Step 1: Install Dependencies
```bash
# Backend
pip install fastapi motor pymongo Pillow aiofiles python-multipart uvicorn

# Frontend  
npm install react-router-dom framer-motion lucide-react
```

### Step 2: Copy Files
```
# Backend
Copy: article_editor_api.py → your_project/backend/

# Frontend
Copy: components/editor/ → your_project/src/components/
Copy: pages/EditorDashboardPage.js → your_project/src/pages/
Copy: pages/ArticleEditorPage.js → your_project/src/pages/
Copy: hooks/useArticleEditor.js → your_project/src/hooks/
```

### Step 3: Add Backend Routes
Add to your FastAPI server:
```python
# Import endpoints
from article_editor_api import (
    create_article_endpoint, get_articles_endpoint, get_article_endpoint,
    update_article_endpoint, delete_article_endpoint, upload_image_endpoint,
    publish_article_endpoint, unpublish_article_endpoint, websocket_endpoint,
    ArticleCreate, ArticleUpdate
)

# Add routes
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

# Mount uploads directory
import os
from fastapi.staticfiles import StaticFiles
os.makedirs("/app/uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="/app/uploads"), name="uploads")
```

### Step 4: Add Frontend Routes
Add to your React App.js:
```javascript
import ArticleEditorPage from './pages/ArticleEditorPage';
import EditorDashboardPage from './pages/EditorDashboardPage';

// Add to router
const router = createBrowserRouter([
  {
    path: "/",
    element: <Layout />,
    children: [
      // ... existing routes
      { path: "editor", element: <EditorDashboardPage /> },
      { path: "editor/:articleId", element: <ArticleEditorPage /> },
    ]
  }
]);
```

### Step 5: Environment Variables
```bash
# Backend (.env)
MONGO_URL=mongodb://localhost:27017/your_database

# Frontend (.env)  
REACT_APP_BACKEND_URL=https://yourdomain.com
```

## ✅ Verification

After setup, verify these URLs work:
- **Dashboard**: `/editor` - Shows article listing
- **New Article**: `/editor/new` - Create new article
- **Edit Article**: `/editor/{id}` - Edit existing article
- **API Health**: `/api/health` - Backend health check

## 🎯 Key Features Working

✅ **Complete CRUD**: Create, read, update, delete articles  
✅ **Rich Text Editor**: TinyMCE with image upload  
✅ **Image Management**: Hero images, galleries, inline images  
✅ **Publishing Workflow**: Draft → Published workflow  
✅ **Real-time Collaboration**: WebSocket support  
✅ **Professional Dashboard**: Statistics, search, filtering  
✅ **9 GQ Categories**: Fashion, Business, Technology, etc.  
✅ **Auto-features**: Slug generation, reading time calculation  
✅ **Responsive Design**: Works on desktop and mobile  

## 🔧 Customization

### Change Categories
Edit in `ArticleEditor.js`:
```javascript
const categories = [
  { value: 'your-category', label: 'Your Category', subcategories: ['sub1', 'sub2'] }
];
```

### Styling
- Uses Tailwind CSS classes
- Fully customizable design
- Professional magazine-quality UI

### Upload Directory
Change upload path in `article_editor_api.py`:
```python
upload_dir: str = "/your/custom/path"
```

## 📞 Support

If you encounter issues:
1. Check MongoDB connection
2. Verify all dependencies installed
3. Ensure environment variables set
4. Test API endpoints directly
5. Check browser console for errors

## 🎉 Success!

You now have a complete, professional article editor system that rivals major magazine platforms!