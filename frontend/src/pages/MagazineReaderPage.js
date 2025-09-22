import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { 
  ArrowLeft, 
  ZoomIn, 
  ZoomOut, 
  RotateCw, 
  Download, 
  ChevronLeft, 
  ChevronRight,
  Maximize,
  X
} from 'lucide-react';

const MagazineReaderPage = () => {
  const { magazineId } = useParams();
  const navigate = useNavigate();
  const [magazine, setMagazine] = useState(null);
  const [loading, setLoading] = useState(true);
  const [currentPage, setCurrentPage] = useState(1);
  const [zoom, setZoom] = useState(1);
  const [rotation, setRotation] = useState(0);
  const [isFullscreen, setIsFullscreen] = useState(false);

  useEffect(() => {
    fetchMagazine();
  }, [magazineId]);

  const fetchMagazine = async () => {
    try {
      const response = await fetch(`${import.meta.env.REACT_APP_BACKEND_URL}/api/magazines/${magazineId}`);
      if (response.ok) {
        const data = await response.json();
        setMagazine(data);
      }
    } catch (error) {
      console.error('Error fetching magazine:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleZoomIn = () => {
    setZoom(prev => Math.min(prev + 0.2, 3));
  };

  const handleZoomOut = () => {
    setZoom(prev => Math.max(prev - 0.2, 0.5));
  };

  const handleRotate = () => {
    setRotation(prev => (prev + 90) % 360);
  };

  const handleFullscreen = () => {
    setIsFullscreen(!isFullscreen);
  };

  const handlePageChange = (direction) => {
    if (direction === 'next' && currentPage < (magazine?.pages || 1)) {
      setCurrentPage(prev => prev + 1);
    } else if (direction === 'prev' && currentPage > 1) {
      setCurrentPage(prev => prev - 1);
    }
  };

  const handleDownload = () => {
    if (magazine?.pdf_url) {
      window.open(magazine.pdf_url, '_blank');
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-black flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-white mx-auto mb-4"></div>
          <p className="text-white">Loading magazine...</p>
        </div>
      </div>
    );
  }

  if (!magazine) {
    return (
      <div className="min-h-screen bg-black flex items-center justify-center">
        <div className="text-center">
          <h2 className="text-2xl font-bold text-white mb-4">Magazine not found</h2>
          <button
            onClick={() => navigate('/digital-magazine')}
            className="bg-white text-black px-6 py-2 rounded-lg font-semibold hover:bg-gray-200 transition-colors"
          >
            Back to Magazines
          </button>
        </div>
      </div>
    );
  }

  const containerClass = isFullscreen 
    ? "fixed inset-0 z-50 bg-black" 
    : "min-h-screen bg-black";

  return (
    <div className={containerClass}>
      {/* Header Controls */}
      <div className="bg-black/90 backdrop-blur-sm border-b border-gray-800 sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            {/* Left Controls */}
            <div className="flex items-center gap-4">
              <button
                onClick={() => navigate('/digital-magazine')}
                className="text-white hover:text-gray-300 flex items-center"
              >
                <ArrowLeft className="h-5 w-5 mr-2" />
                Back
              </button>
              
              <div className="text-white">
                <h1 className="font-semibold">{magazine.title}</h1>
                <p className="text-sm text-gray-400">
                  Page {currentPage} of {magazine.pages}
                </p>
              </div>
            </div>
            
            {/* Center Controls */}
            <div className="flex items-center gap-2">
              <button
                onClick={() => handlePageChange('prev')}
                disabled={currentPage === 1}
                className="bg-white/10 hover:bg-white/20 disabled:opacity-50 disabled:cursor-not-allowed text-white p-2 rounded-lg transition-colors"
              >
                <ChevronLeft className="h-5 w-5" />
              </button>
              
              <span className="text-white px-4">
                {currentPage} / {magazine.pages}
              </span>
              
              <button
                onClick={() => handlePageChange('next')}
                disabled={currentPage === magazine.pages}
                className="bg-white/10 hover:bg-white/20 disabled:opacity-50 disabled:cursor-not-allowed text-white p-2 rounded-lg transition-colors"
              >
                <ChevronRight className="h-5 w-5" />
              </button>
            </div>
            
            {/* Right Controls */}
            <div className="flex items-center gap-2">
              <button
                onClick={handleZoomOut}
                className="bg-white/10 hover:bg-white/20 text-white p-2 rounded-lg transition-colors"
              >
                <ZoomOut className="h-5 w-5" />
              </button>
              
              <span className="text-white text-sm px-2">
                {Math.round(zoom * 100)}%
              </span>
              
              <button
                onClick={handleZoomIn}
                className="bg-white/10 hover:bg-white/20 text-white p-2 rounded-lg transition-colors"
              >
                <ZoomIn className="h-5 w-5" />
              </button>
              
              <button
                onClick={handleRotate}
                className="bg-white/10 hover:bg-white/20 text-white p-2 rounded-lg transition-colors"
              >
                <RotateCw className="h-5 w-5" />
              </button>
              
              <button
                onClick={handleFullscreen}
                className="bg-white/10 hover:bg-white/20 text-white p-2 rounded-lg transition-colors"
              >
                {isFullscreen ? <X className="h-5 w-5" /> : <Maximize className="h-5 w-5" />}
              </button>
              
              <button
                onClick={handleDownload}
                className="bg-blue-600 hover:bg-blue-700 text-white p-2 rounded-lg transition-colors"
              >
                <Download className="h-5 w-5" />
              </button>
            </div>
          </div>
        </div>
      </div>
      
      {/* Magazine Viewer */}
      <div className="flex-1 overflow-auto">
        <div className="flex items-center justify-center min-h-full p-4">
          {magazine.pdf_url ? (
            <motion.div
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.3 }}
              className="bg-white rounded-lg shadow-2xl overflow-hidden"
              style={{
                transform: `scale(${zoom}) rotate(${rotation}deg)`,
                transformOrigin: 'center center'
              }}
            >
              <iframe
                src={`${magazine.pdf_url}#page=${currentPage}&zoom=${Math.round(zoom * 100)}`}
                className="w-full h-[80vh] border-0"
                title={magazine.title}
              />
            </motion.div>
          ) : (
            <div className="text-center text-white">
              <p className="text-xl mb-4">Magazine preview not available</p>
              <p className="text-gray-400">Please download the PDF to read this magazine</p>
            </div>
          )}
        </div>
      </div>
      
      {/* Page Navigation */}
      <div className="bg-black/90 backdrop-blur-sm border-t border-gray-800 sticky bottom-0">
        <div className="max-w-2xl mx-auto px-4 py-3">
          <div className="flex items-center justify-center gap-1">
            {Array.from({ length: Math.min(magazine.pages, 10) }, (_, i) => i + 1).map((page) => (
              <button
                key={page}
                onClick={() => setCurrentPage(page)}
                className={`w-8 h-8 rounded text-sm font-medium transition-colors ${
                  currentPage === page
                    ? 'bg-white text-black'
                    : 'bg-white/10 text-white hover:bg-white/20'
                }`}
              >
                {page}
              </button>
            ))}
            {magazine.pages > 10 && (
              <span className="text-white text-sm px-2">
                ... {magazine.pages}
              </span>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default MagazineReaderPage;