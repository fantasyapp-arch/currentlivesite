import { useState, useEffect, useCallback } from 'react';

const useArticleEditor = (articleId = null) => {
  const [article, setArticle] = useState({
    title: '',
    slug: '',
    dek: '',
    body: '',
    category: 'fashion',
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

  const [loading, setLoading] = useState(false);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState(null);
  const [saveStatus, setSaveStatus] = useState(''); // 'saving', 'saved', 'error'

  // Load article if editing existing one
  useEffect(() => {
    if (articleId && articleId !== 'new') {
      loadArticle(articleId);
    }
  }, [articleId]);

  const loadArticle = useCallback(async (id) => {
    setLoading(true);
    setError(null);
    
    try {
      const response = await fetch(`${import.meta.env.REACT_APP_BACKEND_URL}/api/editor/articles/${id}`);
      
      if (response.ok) {
        const data = await response.json();
        setArticle(data);
      } else {
        throw new Error('Failed to load article');
      }
    } catch (err) {
      setError(err.message);
      console.error('Error loading article:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const saveArticle = useCallback(async (isAutoSave = false) => {
    if (!article.title || !article.body) {
      if (!isAutoSave) {
        setError('Please fill in title and content');
      }
      return null;
    }

    setSaving(true);
    if (!isAutoSave) setSaveStatus('saving');
    setError(null);

    try {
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
        
        return savedArticle;
      } else {
        throw new Error('Failed to save article');
      }
    } catch (err) {
      setError(err.message);
      if (!isAutoSave) {
        setSaveStatus('error');
        setTimeout(() => setSaveStatus(''), 3000);
      }
      console.error('Error saving article:', err);
      return null;
    } finally {
      setSaving(false);
    }
  }, [article, articleId]);

  const publishArticle = useCallback(async (id = null) => {
    const targetId = id || article._id;
    if (!targetId) return false;

    try {
      const response = await fetch(`${import.meta.env.REACT_APP_BACKEND_URL}/api/editor/articles/${targetId}/publish`, {
        method: 'POST'
      });

      if (response.ok) {
        if (id === article._id || !id) {
          await loadArticle(targetId);
        }
        return true;
      } else {
        throw new Error('Failed to publish article');
      }
    } catch (err) {
      setError(err.message);
      console.error('Error publishing article:', err);
      return false;
    }
  }, [article._id, loadArticle]);

  const unpublishArticle = useCallback(async (id = null) => {
    const targetId = id || article._id;
    if (!targetId) return false;

    try {
      const response = await fetch(`${import.meta.env.REACT_APP_BACKEND_URL}/api/editor/articles/${targetId}/unpublish`, {
        method: 'POST'
      });

      if (response.ok) {
        if (id === article._id || !id) {
          await loadArticle(targetId);
        }
        return true;
      } else {
        throw new Error('Failed to unpublish article');
      }
    } catch (err) {
      setError(err.message);
      console.error('Error unpublishing article:', err);
      return false;
    }
  }, [article._id, loadArticle]);

  const uploadImage = useCallback(async (file) => {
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
    } catch (err) {
      setError(err.message);
      console.error('Error uploading image:', err);
      throw err;
    }
  }, []);

  const updateArticle = useCallback((field, value) => {
    setArticle(prev => {
      const updated = { ...prev, [field]: value };
      
      // Auto-generate slug when title changes
      if (field === 'title') {
        updated.slug = value
          .toLowerCase()
          .replace(/[^\w\s-]/g, '')
          .replace(/[-\s]+/g, '-')
          .trim();
      }
      
      // Auto-calculate reading time when body changes
      if (field === 'body') {
        const wordsPerMinute = 200;
        const words = value.split(/\s+/).length;
        updated.reading_time = Math.max(1, Math.round(words / wordsPerMinute));
      }
      
      return updated;
    });
  }, []);

  const addTag = useCallback((tag) => {
    if (tag.trim() && !article.tags.includes(tag.trim())) {
      setArticle(prev => ({
        ...prev,
        tags: [...prev.tags, tag.trim()]
      }));
    }
  }, [article.tags]);

  const removeTag = useCallback((tagToRemove) => {
    setArticle(prev => ({
      ...prev,
      tags: prev.tags.filter(tag => tag !== tagToRemove)
    }));
  }, []);

  const addToGallery = useCallback(async (file) => {
    try {
      const imageUrl = await uploadImage(file);
      setArticle(prev => ({
        ...prev,
        gallery: [...prev.gallery, imageUrl]
      }));
      return imageUrl;
    } catch (err) {
      throw err;
    }
  }, [uploadImage]);

  const removeFromGallery = useCallback((index) => {
    setArticle(prev => ({
      ...prev,
      gallery: prev.gallery.filter((_, i) => i !== index)
    }));
  }, []);

  const setHeroImage = useCallback(async (file) => {
    try {
      const imageUrl = await uploadImage(file);
      setArticle(prev => ({
        ...prev,
        hero_image: imageUrl
      }));
      return imageUrl;
    } catch (err) {
      throw err;
    }
  }, [uploadImage]);

  return {
    // State
    article,
    loading,
    saving,
    error,
    saveStatus,
    
    // Actions
    loadArticle,
    saveArticle,
    publishArticle,
    unpublishArticle,
    uploadImage,
    updateArticle,
    addTag,
    removeTag,
    addToGallery,
    removeFromGallery,
    setHeroImage,
    
    // Utilities
    setArticle,
    setError,
    setSaveStatus
  };
};

export default useArticleEditor;