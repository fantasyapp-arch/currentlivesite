# Dependencies for Article Editor Integration

## Backend Dependencies (Python)

Add to your `requirements.txt`:

```txt
fastapi>=0.104.0
motor>=3.3.0
pymongo>=4.6.0
Pillow>=10.0.0
aiofiles>=23.0.0
python-multipart>=0.0.6
uvicorn>=0.24.0
```

Install command:
```bash
pip install fastapi motor pymongo Pillow aiofiles python-multipart uvicorn
```

## Frontend Dependencies (Node.js)

Add to your `package.json`:

```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.20.0",
    "framer-motion": "^10.16.0",
    "lucide-react": "^0.294.0"
  }
}
```

Install command:
```bash
npm install react-router-dom framer-motion lucide-react
# or
yarn add react-router-dom framer-motion lucide-react
```

## CSS Framework (Required)

The editor uses **Tailwind CSS**. If not already installed:

```bash
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

Add to your `tailwind.config.js`:
```javascript
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

Add to your main CSS file:
```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

## Rich Text Editor (TinyMCE)

The editor uses TinyMCE loaded from CDN (no installation required).

For production, consider getting a TinyMCE API key from https://www.tiny.cloud/

## Database (MongoDB)

Ensure MongoDB is running and accessible via the connection string in your environment variables.

## File Storage

The editor uploads files to a local `/uploads` directory. For production, consider:

- AWS S3
- Google Cloud Storage  
- Cloudinary
- Local CDN

## Environment Variables

### Backend (.env)
```env
MONGO_URL=mongodb://localhost:27017/your_database_name
```

### Frontend (.env)
```env
REACT_APP_BACKEND_URL=https://yourdomain.com
```

## Optional Dependencies

### For Authentication (if needed)
```bash
pip install python-jose[cryptography] passlib[bcrypt]
```

### For Production Deployment
```bash
pip install gunicorn
```

### For Image Processing Enhancement
```bash
pip install opencv-python  # Advanced image processing
```

## System Requirements

- **Python**: 3.8 or higher
- **Node.js**: 16 or higher  
- **MongoDB**: 4.4 or higher
- **RAM**: Minimum 2GB (4GB+ recommended)
- **Storage**: 10GB+ for image uploads

## Browser Support

The editor supports:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Development Tools (Optional)

For development and debugging:
```bash
# Backend
pip install pytest black flake8

# Frontend  
npm install -D @types/react @types/react-dom
```