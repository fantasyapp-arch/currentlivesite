import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { ArrowLeft, Download, Eye, Calendar, FileText, Star } from 'lucide-react';
import { Link } from 'react-router-dom';

const DigitalMagazinePage = () => {
  const [magazines, setMagazines] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchMagazines();
  }, []);

  const fetchMagazines = async () => {
    try {
      const response = await fetch(`${import.meta.env.REACT_APP_BACKEND_URL}/api/magazines`);
      if (response.ok) {
        const data = await response.json();
        setMagazines(data);
      }
    } catch (error) {
      console.error('Error fetching magazines:', error);
    } finally {
      setLoading(false);
    }
  };

  const handlePreview = (magazine) => {
    // Open magazine preview in new tab
    window.open(`/magazine-reader/${magazine._id}`, '_blank');
  };

  const handleDownload = (magazine) => {
    // Handle magazine download
    if (magazine.pdf_url) {
      window.open(magazine.pdf_url, '_blank');
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-gray-900 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading digital magazines...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-white">
      {/* Header */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-6xl mx-auto px-6 py-6">
          <div className="flex items-center justify-between">
            <div>
              <Link 
                to="/" 
                className="inline-flex items-center text-gray-600 hover:text-gray-900 mb-4"
              >
                <ArrowLeft className="h-4 w-4 mr-2" />
                Back to Home
              </Link>
              <h1 className="text-4xl font-serif font-bold text-gray-900">Digital Magazine</h1>
              <p className="text-gray-600 mt-2">Explore our premium digital editions</p>
            </div>
          </div>
        </div>
      </div>

      {/* Magazine Grid */}
      <div className="max-w-6xl mx-auto px-6 py-12">
        {magazines.length === 0 ? (
          <div className="text-center py-20">
            <FileText className="h-16 w-16 text-gray-400 mx-auto mb-4" />
            <h3 className="text-xl font-semibold text-gray-900 mb-2">No magazines available</h3>
            <p className="text-gray-600">Check back soon for our latest digital editions.</p>
          </div>
        ) : (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
            {magazines.map((magazine, index) => (
              <motion.div
                key={magazine._id}
                initial={{ opacity: 0, y: 30 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.1 }}
                className="group"
              >
                <div className="bg-white rounded-xl shadow-lg overflow-hidden hover:shadow-2xl transition-all duration-500 transform hover:-translate-y-2">
                  {/* Magazine Cover */}
                  <div className="relative overflow-hidden bg-gradient-to-br from-gray-900 to-gray-700 h-80">
                    {magazine.cover_image ? (
                      <img
                        src={magazine.cover_image}
                        alt={magazine.title}
                        className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                      />
                    ) : (
                      <div className="w-full h-full flex items-center justify-center">
                        <FileText className="h-20 w-20 text-white/50" />
                      </div>
                    )}
                    
                    {/* Overlay */}
                    <div className="absolute inset-0 bg-black/20 group-hover:bg-black/40 transition-colors duration-300"></div>
                    
                    {/* Preview Badge */}
                    {magazine.is_free_preview && (
                      <div className="absolute top-4 left-4">
                        <span className="bg-green-500 text-white px-3 py-1 rounded-full text-sm font-semibold">
                          Free Preview
                        </span>
                      </div>
                    )}
                    
                    {/* Action Buttons */}
                    <div className="absolute bottom-4 left-4 right-4 opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                      <div className="flex gap-2">
                        <button
                          onClick={() => handlePreview(magazine)}
                          className="flex-1 bg-white/90 backdrop-blur-sm text-gray-900 px-4 py-2 rounded-lg font-semibold hover:bg-white transition-colors duration-200 flex items-center justify-center"
                        >
                          <Eye className="h-4 w-4 mr-2" />
                          Preview
                        </button>
                        <button
                          onClick={() => handleDownload(magazine)}
                          className="bg-blue-600/90 backdrop-blur-sm text-white px-4 py-2 rounded-lg font-semibold hover:bg-blue-700 transition-colors duration-200"
                        >
                          <Download className="h-4 w-4" />
                        </button>
                      </div>
                    </div>
                  </div>
                  
                  {/* Magazine Info */}
                  <div className="p-6">
                    <h3 className="text-xl font-bold text-gray-900 mb-2 line-clamp-2">
                      {magazine.title}
                    </h3>
                    
                    <div className="flex items-center gap-4 text-sm text-gray-600 mb-3">
                      <span className="flex items-center">
                        <Calendar className="h-4 w-4 mr-1" />
                        {new Date(magazine.publication_date).toLocaleDateString('en-US', {
                          month: 'long',
                          year: 'numeric'
                        })}
                      </span>
                      <span>{magazine.pages} pages</span>
                    </div>
                    
                    <p className="text-gray-600 text-sm mb-4 line-clamp-3">
                      {magazine.description}
                    </p>
                    
                    {/* Featured Articles */}
                    {magazine.featured_articles && magazine.featured_articles.length > 0 && (
                      <div className="mb-4">
                        <h4 className="text-sm font-semibold text-gray-900 mb-2 flex items-center">
                          <Star className="h-4 w-4 mr-1 text-yellow-500" />
                          Featured Stories
                        </h4>
                        <div className="text-xs text-gray-600">
                          {magazine.featured_articles.length} premium articles
                        </div>
                      </div>
                    )}
                    
                    {/* Price */}
                    <div className="flex items-center justify-between">
                      <div>
                        {magazine.is_free_preview ? (
                          <span className="text-green-600 font-semibold">Free Preview</span>
                        ) : (
                          <span className="text-2xl font-bold text-gray-900">
                            ₹{magazine.price}
                          </span>
                        )}
                      </div>
                      <div className="text-sm text-gray-500">
                        {magazine.issue_number}
                      </div>
                    </div>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default DigitalMagazinePage;