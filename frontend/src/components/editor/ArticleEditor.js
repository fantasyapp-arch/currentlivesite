import React, { useState, useEffect, useRef } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { 
  Save, 
  Eye, 
  Upload, 
  X, 
  Plus, 
  Trash2, 
  Settings,
  Globe,
  Clock,
  User,
  Tag,
  Image as ImageIcon,
  ArrowLeft,
  CheckCircle,
  AlertCircle
} from 'lucide-react';
import RichTextEditor from './RichTextEditor';

const ArticleEditor = () => {
  const { articleId } = useParams();
  const navigate = useNavigate();
  const editorRef = useRef(null);
  const [article, setArticle] = useState({
    title: '',
    slug: '',
    dek: '',
    body: '',
    category: 'lifestyle',
    subcategory: '',
    tags: [],
    author_name: '',
    author_id: '',
    hero_image: '',
    gallery: [],
    is_premium: false,
    is_featured: false,
    is_trending: false,
    is_sponsored: false,
    reading_time: null
  });
  
  const [isLoading, setIsLoading] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const [isPreviewMode, setIsPreviewMode] = useState(false);
  const [saveStatus, setSaveStatus] = useState(''); // 'saving', 'saved', 'error'
  const [newTag, setNewTag] = useState('');
  const [websocket, setWebsocket] = useState(null);

  // Categories matching GQ India structure (9 categories as mentioned in test results)
  const categories = [
    { value: 'fashion', label: 'Fashion', subcategories: ['men', 'women', 'luxury', 'accessories', 'trends'] },
    { value: 'business', label: 'Business', subcategories: ['entrepreneurship', 'leadership', 'startups', 'finance'] },
    { value: 'technology', label: 'Technology', subcategories: ['gadgets', 'innovation', 'luxury tech', 'reviews'] },
    { value: 'finance', label: 'Finance', subcategories: ['investment', 'wealth', 'banking', 'cryptocurrency'] },
    { value: 'travel', label: 'Travel', subcategories: ['destinations', 'guides', 'adventure', 'culture'] },
    { value: 'health', label: 'Health', subcategories: ['fitness', 'wellness', 'nutrition', 'mental health'] },
    { value: 'culture', label: 'Culture', subcategories: ['arts', 'books', 'music', 'society'] },
    { value: 'art', label: 'Art', subcategories: ['contemporary', 'exhibitions', 'collectors', 'galleries'] },
    { value: 'entertainment', label: 'Entertainment', subcategories: ['movies', 'shows', 'celebrities', 'music'] }
  ];

  // Initialize WebSocket connection for real-time updates
  useEffect(() => {
    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    const wsUrl = `${protocol}//${window.location.host}/ws/editor`;
    
    try {
      const ws = new WebSocket(wsUrl);
      
      ws.onopen = () => {
        console.log('WebSocket connected');
        setWebsocket(ws);
      };
      
      ws.onmessage = (event) => {
        const data = JSON.parse(event.data);
        // Handle real-time updates from other editors
        if (data.type === 'article_updated' && data.article._id === articleId) {
          // Show notification about external updates
          setSaveStatus('external_update');
          setTimeout(() => setSaveStatus(''), 3000);
        }
      };
      
      ws.onclose = () => {
        console.log('WebSocket disconnected');
        setWebsocket(null);
      };
      
      return () => {
        if (ws.readyState === WebSocket.OPEN) {
          ws.close();
        }
      };
    } catch (error) {
      console.error('WebSocket connection failed:', error);
    }
  }, [articleId]);

  // Load article if editing existing one
  useEffect(() => {
    if (articleId && articleId !== 'new') {
      loadArticle(articleId);
    }
  }, [articleId]);

  // Auto-save functionality
  useEffect(() => {
    const autoSaveInterval = setInterval(() => {
      if (article.title && article.body && !isSaving) {
        handleSave(true); // Silent auto-save
      }
    }, 30000); // Auto-save every 30 seconds

    return () => clearInterval(autoSaveInterval);
  }, [article, isSaving]);

  const loadArticle = async (id) => {
    setIsLoading(true);
    try {
      const response = await fetch(`${import.meta.env.REACT_APP_BACKEND_URL}/api/editor/articles/${id}`);
      if (response.ok) {
        const data = await response.json();
        setArticle(data);
      } else {
        throw new Error('Failed to load article');
      }
    } catch (error) {
      console.error('Error loading article:', error);
      setSaveStatus('error');
    } finally {
      setIsLoading(false);
    }
  };

  const generateSlug = (title) => {
    return title
      .toLowerCase()
      .replace(/[^\w\s-]/g, '')
      .replace(/[-\s]+/g, '-')
      .trim();
  };

  const calculateReadingTime = (text) => {
    const wordsPerMinute = 200;
    const words = text.split(/\s+/).length;
    return Math.max(1, Math.round(words / wordsPerMinute));
  };

  const handleInputChange = (field, value) => {
    setArticle(prev => {
      const updated = { ...prev, [field]: value };
      
      // Auto-generate slug when title changes
      if (field === 'title') {
        updated.slug = generateSlug(value);
      }
      
      // Auto-calculate reading time when body changes
      if (field === 'body') {
        updated.reading_time = calculateReadingTime(value);
      }
      
      return updated;
    });
  };

  const handleImageUpload = async (file) => {
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch(`${import.meta.env.REACT_APP_BACKEND_URL}/api/editor/upload`, {
        method: 'POST',
        body: formData
      });

      if (response.ok) {
        const data = await response.json();
        return data.url;
      } else {
        throw new Error('Upload failed');
      }
    } catch (error) {
      console.error('Error uploading image:', error);
      throw error;
    }
  };

  const handleHeroImageUpload = async (file) => {
    try {
      const imageUrl = await handleImageUpload(file);
      handleInputChange('hero_image', imageUrl);
    } catch (error) {
      alert('Failed to upload hero image');
    }
  };

  const addToGallery = async (file) => {
    try {
      const imageUrl = await handleImageUpload(file);
      setArticle(prev => ({
        ...prev,
        gallery: [...prev.gallery, imageUrl]
      }));
    } catch (error) {
      alert('Failed to upload gallery image');
    }
  };

  const removeFromGallery = (index) => {
    setArticle(prev => ({
      ...prev,
      gallery: prev.gallery.filter((_, i) => i !== index)
    }));
  };

  const addTag = () => {
    if (newTag.trim() && !article.tags.includes(newTag.trim())) {
      setArticle(prev => ({
        ...prev,
        tags: [...prev.tags, newTag.trim()]
      }));
      setNewTag('');
    }
  };

  const removeTag = (tagToRemove) => {
    setArticle(prev => ({
      ...prev,
      tags: prev.tags.filter(tag => tag !== tagToRemove)
    }));
  };

  const handleSave = async (isAutoSave = false) => {
    if (!article.title || !article.body) {
      if (!isAutoSave) {
        alert('Please fill in title and content');
      }
      return;
    }

    setIsSaving(true);
    if (!isAutoSave) setSaveStatus('saving');

    try {
      // Get latest content from editor
      if (editorRef.current) {
        const editorContent = editorRef.current.getContent();
        article.body = editorContent;
      }

      const url = articleId && articleId !== 'new'
        ? `${import.meta.env.REACT_APP_BACKEND_URL}/api/editor/articles/${articleId}`
        : `${import.meta.env.REACT_APP_BACKEND_URL}/api/editor/articles`;
      
      const method = articleId && articleId !== 'new' ? 'PUT' : 'POST';

      const response = await fetch(url, {
        method,
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(article)
      });

      if (response.ok) {
        const savedArticle = await response.json();
        setArticle(savedArticle);
        
        if (!isAutoSave) {
          setSaveStatus('saved');
          setTimeout(() => setSaveStatus(''), 3000);
        }
        
        // Navigate to edit mode if creating new article
        if (articleId === 'new') {
          navigate(`/editor/${savedArticle._id}`, { replace: true });
        }
      } else {
        throw new Error('Failed to save article');
      }
    } catch (error) {
      console.error('Error saving article:', error);
      if (!isAutoSave) {
        setSaveStatus('error');
        setTimeout(() => setSaveStatus(''), 3000);
      }
    } finally {
      setIsSaving(false);
    }
  };

  const handlePublish = async () => {
    if (!article._id) {
      await handleSave();
      if (!article._id) return;
    }

    try {
      const response = await fetch(`${import.meta.env.REACT_APP_BACKEND_URL}/api/editor/articles/${article._id}/publish`, {
        method: 'POST'
      });

      if (response.ok) {
        alert('Article published successfully!');
        loadArticle(article._id); // Reload to get updated published_at
      } else {
        throw new Error('Failed to publish article');
      }
    } catch (error) {
      console.error('Error publishing article:', error);
      alert('Failed to publish article');
    }
  };

  const handlePreview = () => {
    setIsPreviewMode(!isPreviewMode);
  };

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading article...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-4">
              <button
                onClick={() => navigate('/editor')}
                className="flex items-center text-gray-600 hover:text-gray-900"
              >
                <ArrowLeft className="h-5 w-5 mr-2" />
                Back to Editor
              </button>
              
              <div className="flex items-center space-x-2">
                <h1 className="text-xl font-semibold text-gray-900">
                  {articleId === 'new' ? 'New Article' : 'Edit Article'}
                </h1>
                
                {/* Save Status Indicator */}
                {saveStatus === 'saving' && (
                  <div className="flex items-center text-blue-600">
                    <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-blue-600 mr-2"></div>
                    <span className="text-sm">Saving...</span>
                  </div>
                )}
                {saveStatus === 'saved' && (
                  <div className="flex items-center text-green-600">
                    <CheckCircle className="h-4 w-4 mr-2" />
                    <span className="text-sm">Saved</span>
                  </div>
                )}
                {saveStatus === 'error' && (
                  <div className="flex items-center text-red-600">
                    <AlertCircle className="h-4 w-4 mr-2" />
                    <span className="text-sm">Error saving</span>
                  </div>
                )}
                {saveStatus === 'external_update' && (
                  <div className="flex items-center text-orange-600">
                    <AlertCircle className="h-4 w-4 mr-2" />
                    <span className="text-sm">Updated by another editor</span>
                  </div>
                )}
              </div>
            </div>

            <div className="flex items-center space-x-3">
              <button
                onClick={handlePreview}
                className="flex items-center px-4 py-2 text-gray-700 bg-gray-100 rounded-lg hover:bg-gray-200 transition-colors"
              >
                <Eye className="h-4 w-4 mr-2" />
                {isPreviewMode ? 'Edit' : 'Preview'}
              </button>
              
              <button
                onClick={() => handleSave(false)}
                disabled={isSaving}
                className="flex items-center px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 transition-colors"
              >
                <Save className="h-4 w-4 mr-2" />
                {isSaving ? 'Saving...' : 'Save'}
              </button>
              
              <button
                onClick={handlePublish}
                className="flex items-center px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors"
              >
                <Globe className="h-4 w-4 mr-2" />
                Publish
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-6 py-8">
        {isPreviewMode ? (
          /* Preview Mode */
          <div className="bg-white rounded-lg shadow-sm p-8">
            <div className="max-w-4xl mx-auto">
              {/* Article Preview */}
              <div className="mb-6">
                <div className="inline-block bg-gray-100 text-gray-800 px-3 py-1 rounded-full text-sm font-medium uppercase tracking-wide mb-4">
                  {article.category}
                </div>
                <h1 className="text-4xl font-serif font-bold text-gray-900 mb-4 leading-tight">
                  {article.title}
                </h1>
                <p className="text-xl text-gray-600 leading-relaxed mb-6">
                  {article.dek}
                </p>
                
                <div className="flex items-center space-x-6 text-sm text-gray-500 mb-8">
                  <span className="flex items-center">
                    <User className="h-4 w-4 mr-2" />
                    {article.author_name}
                  </span>
                  <span className="flex items-center">
                    <Clock className="h-4 w-4 mr-2" />
                    {article.reading_time || calculateReadingTime(article.body)} min read
                  </span>
                </div>
              </div>

              {/* Hero Image */}
              {article.hero_image && (
                <img
                  src={article.hero_image}
                  alt={article.title}
                  className="w-full h-96 object-contain bg-gray-100 rounded-lg mb-8"
                />
              )}

              {/* Article Content */}
              <div 
                className="prose prose-lg max-w-none"
                dangerouslySetInnerHTML={{ __html: article.body }}
              />

              {/* Gallery */}
              {article.gallery && article.gallery.length > 0 && (
                <div className="mt-12">
                  <h3 className="text-2xl font-serif font-bold mb-6">Gallery</h3>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    {article.gallery.map((image, index) => (
                      <img
                        key={index}
                        src={image}
                        alt={`Gallery image ${index + 1}`}
                        className="w-full h-64 object-contain bg-gray-100 rounded-lg"
                      />
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        ) : (
          /* Edit Mode */
          <div className="grid grid-cols-1 lg:grid-cols-4 gap-8">
            {/* Main Editor */}
            <div className="lg:col-span-3">
              <div className="bg-white rounded-lg shadow-sm p-6">
                {/* Title */}
                <div className="mb-6">
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Article Title
                  </label>
                  <input
                    type="text"
                    value={article.title}
                    onChange={(e) => handleInputChange('title', e.target.value)}
                    placeholder="Enter article title..."
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent text-xl font-semibold"
                  />
                </div>

                {/* Slug */}
                <div className="mb-6">
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    URL Slug
                  </label>
                  <input
                    type="text"
                    value={article.slug}
                    onChange={(e) => handleInputChange('slug', e.target.value)}
                    placeholder="article-url-slug"
                    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent font-mono text-sm"
                  />
                </div>

                {/* Excerpt/Dek */}
                <div className="mb-6">
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Article Excerpt (Dek)
                  </label>
                  <textarea
                    value={article.dek}
                    onChange={(e) => handleInputChange('dek', e.target.value)}
                    placeholder="Brief description of the article..."
                    rows={3}
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  />
                </div>

                {/* Hero Image */}
                <div className="mb-6">
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Hero Image
                  </label>
                  <div className="border-2 border-dashed border-gray-300 rounded-lg p-6 text-center">
                    {article.hero_image ? (
                      <div className="relative">
                        <img
                          src={article.hero_image}
                          alt="Hero"
                          className="w-full h-48 object-contain bg-gray-100 rounded-lg mx-auto"
                        />
                        <button
                          onClick={() => handleInputChange('hero_image', '')}
                          className="absolute top-2 right-2 p-1 bg-red-500 text-white rounded-full hover:bg-red-600"
                        >
                          <X className="h-4 w-4" />
                        </button>
                      </div>
                    ) : (
                      <div>
                        <ImageIcon className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                        <label className="cursor-pointer">
                          <span className="text-blue-600 hover:text-blue-500 font-medium">
                            Upload hero image
                          </span>
                          <input
                            type="file"
                            className="hidden"
                            accept="image/*"
                            onChange={(e) => {
                              const file = e.target.files[0];
                              if (file) handleHeroImageUpload(file);
                            }}
                          />
                        </label>
                      </div>
                    )}
                  </div>
                </div>

                {/* Rich Text Editor */}
                <div className="mb-6">
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Article Content
                  </label>
                  <RichTextEditor
                    ref={editorRef}
                    value={article.body}
                    onChange={(content) => handleInputChange('body', content)}
                    onImageUpload={handleImageUpload}
                    placeholder="Start writing your article..."
                  />
                </div>
              </div>
            </div>

            {/* Sidebar */}
            <div className="lg:col-span-1">
              <div className="space-y-6">
                {/* Publish Settings */}
                <div className="bg-white rounded-lg shadow-sm p-6">
                  <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
                    <Settings className="h-5 w-5 mr-2" />
                    Settings
                  </h3>
                  
                  {/* Category */}
                  <div className="mb-4">
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Category
                    </label>
                    <select
                      value={article.category}
                      onChange={(e) => handleInputChange('category', e.target.value)}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    >
                      {categories.map(cat => (
                        <option key={cat.value} value={cat.value}>{cat.label}</option>
                      ))}
                    </select>
                  </div>

                  {/* Subcategory */}
                  <div className="mb-4">
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Subcategory
                    </label>
                    <select
                      value={article.subcategory}
                      onChange={(e) => handleInputChange('subcategory', e.target.value)}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    >
                      <option value="">Select subcategory</option>
                      {categories.find(cat => cat.value === article.category)?.subcategories.map(sub => (
                        <option key={sub} value={sub}>{sub}</option>
                      ))}
                    </select>
                  </div>

                  {/* Author */}
                  <div className="mb-4">
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Author Name
                    </label>
                    <input
                      type="text"
                      value={article.author_name}
                      onChange={(e) => handleInputChange('author_name', e.target.value)}
                      placeholder="Author name"
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    />
                  </div>

                  <div className="mb-4">
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Author ID
                    </label>
                    <input
                      type="text"
                      value={article.author_id}
                      onChange={(e) => handleInputChange('author_id', e.target.value)}
                      placeholder="author-id"
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    />
                  </div>

                  {/* Checkboxes */}
                  <div className="space-y-3">
                    <label className="flex items-center">
                      <input
                        type="checkbox"
                        checked={article.is_featured}
                        onChange={(e) => handleInputChange('is_featured', e.target.checked)}
                        className="rounded border-gray-300 text-blue-600 focus:ring-blue-500"
                      />
                      <span className="ml-2 text-sm text-gray-700">Featured Article</span>
                    </label>
                    
                    <label className="flex items-center">
                      <input
                        type="checkbox"
                        checked={article.is_trending}
                        onChange={(e) => handleInputChange('is_trending', e.target.checked)}
                        className="rounded border-gray-300 text-blue-600 focus:ring-blue-500"
                      />
                      <span className="ml-2 text-sm text-gray-700">Trending</span>
                    </label>
                    
                    <label className="flex items-center">
                      <input
                        type="checkbox"
                        checked={article.is_premium}
                        onChange={(e) => handleInputChange('is_premium', e.target.checked)}
                        className="rounded border-gray-300 text-blue-600 focus:ring-blue-500"
                      />
                      <span className="ml-2 text-sm text-gray-700">Premium Content</span>
                    </label>
                    
                    <label className="flex items-center">
                      <input
                        type="checkbox"
                        checked={article.is_sponsored}
                        onChange={(e) => handleInputChange('is_sponsored', e.target.checked)}
                        className="rounded border-gray-300 text-blue-600 focus:ring-blue-500"
                      />
                      <span className="ml-2 text-sm text-gray-700">Sponsored</span>
                    </label>
                  </div>
                </div>

                {/* Tags */}
                <div className="bg-white rounded-lg shadow-sm p-6">
                  <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
                    <Tag className="h-5 w-5 mr-2" />
                    Tags
                  </h3>
                  
                  <div className="flex flex-wrap gap-2 mb-3">
                    {article.tags.map((tag, index) => (
                      <span
                        key={index}
                        className="inline-flex items-center px-3 py-1 rounded-full text-sm bg-blue-100 text-blue-800"
                      >
                        {tag}
                        <button
                          onClick={() => removeTag(tag)}
                          className="ml-2 text-blue-600 hover:text-blue-800"
                        >
                          <X className="h-3 w-3" />
                        </button>
                      </span>
                    ))}
                  </div>
                  
                  <div className="flex">
                    <input
                      type="text"
                      value={newTag}
                      onChange={(e) => setNewTag(e.target.value)}
                      onKeyPress={(e) => e.key === 'Enter' && addTag()}
                      placeholder="Add tag"
                      className="flex-1 px-3 py-2 border border-gray-300 rounded-l-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    />
                    <button
                      onClick={addTag}
                      className="px-4 py-2 bg-blue-600 text-white rounded-r-lg hover:bg-blue-700"
                    >
                      <Plus className="h-4 w-4" />
                    </button>
                  </div>
                </div>

                {/* Gallery */}
                <div className="bg-white rounded-lg shadow-sm p-6">
                  <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
                    <ImageIcon className="h-5 w-5 mr-2" />
                    Gallery
                  </h3>
                  
                  <div className="space-y-3 mb-4">
                    {article.gallery.map((image, index) => (
                      <div key={index} className="relative">
                        <img
                          src={image}
                          alt={`Gallery ${index + 1}`}
                          className="w-full h-24 object-contain bg-gray-100 rounded-lg"
                        />
                        <button
                          onClick={() => removeFromGallery(index)}
                          className="absolute top-1 right-1 p-1 bg-red-500 text-white rounded-full hover:bg-red-600"
                        >
                          <X className="h-3 w-3" />
                        </button>
                      </div>
                    ))}
                  </div>
                  
                  <label className="w-full flex flex-col items-center px-4 py-6 bg-gray-50 text-blue-600 rounded-lg border-2 border-gray-300 border-dashed cursor-pointer hover:bg-gray-100">
                    <Upload className="h-8 w-8 mb-2" />
                    <span className="text-sm font-medium">Add to Gallery</span>
                    <input
                      type="file"
                      className="hidden"
                      accept="image/*"
                      onChange={(e) => {
                        const file = e.target.files[0];
                        if (file) addToGallery(file);
                      }}
                    />
                  </label>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default ArticleEditor;