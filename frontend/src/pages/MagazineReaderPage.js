import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

const MagazineReaderPage = () => {
  const navigate = useNavigate();
  const [currentPage, setCurrentPage] = useState(1);
  const totalPages = 6;

  // Magazine pages from your original implementation
  const magazinePages = [
    "https://justurbane.in/magazine-pages/page-1.png",
    "https://justurbane.in/magazine-pages/page-2.png", 
    "https://justurbane.in/magazine-pages/page-3.png",
    "https://justurbane.in/magazine-pages/page-4.png",
    "https://justurbane.in/magazine-pages/page-5.png",
    "https://justurbane.in/magazine-pages/page-6.png"
  ];

  const handlePageChange = (page) => {
    if (page >= 1 && page <= totalPages) {
      setCurrentPage(page);
    }
  };

  return (
    <div className="min-h-screen bg-gray-100 flex flex-col items-center justify-center p-4">
      {/* Header */}
      <div className="w-full max-w-4xl mb-6 text-center">
        <button
          onClick={() => navigate('/issues')}
          className="mb-4 text-blue-600 hover:text-blue-800 font-semibold"
        >
          ← Back to Digital Magazine
        </button>
        <h1 className="text-2xl font-bold text-gray-900 mb-2">JUST URBANE - August 2025 Cover</h1>
        <p className="text-gray-600">Page {currentPage} of {totalPages}</p>
      </div>

      {/* Magazine Page Display */}
      <div className="bg-white rounded-lg shadow-2xl p-6 max-w-4xl w-full">
        <div className="flex justify-center mb-6">
          <img
            src={magazinePages[currentPage - 1]}
            alt={`JUST URBANE - August 2025 Cover - Page ${currentPage}`}
            className="max-w-full h-auto shadow-lg rounded"
            style={{ maxHeight: '70vh' }}
          />
        </div>

        {/* Navigation Controls */}
        <div className="flex items-center justify-center space-x-4 mb-4">
          <button
            onClick={() => handlePageChange(currentPage - 1)}
            disabled={currentPage === 1}
            className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed"
          >
            Previous
          </button>
          
          <span className="text-gray-700 font-semibold">
            {currentPage} / {totalPages}
          </span>
          
          <button
            onClick={() => handlePageChange(currentPage + 1)}
            disabled={currentPage === totalPages}
            className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed"
          >
            Next
          </button>
        </div>

        {/* Page Numbers */}
        <div className="flex justify-center space-x-2">
          {Array.from({ length: totalPages }, (_, i) => i + 1).map((page) => (
            <button
              key={page}
              onClick={() => handlePageChange(page)}
              className={`w-8 h-8 rounded-full text-sm font-semibold transition-colors ${
                currentPage === page
                  ? 'bg-blue-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              }`}
            >
              {page}
            </button>
          ))}
        </div>
      </div>

      {/* Footer */}
      <div className="mt-6 text-center">
        <p className="text-sm text-gray-500">
          This is a preview of Just Urbane Magazine - August 2025 Issue
        </p>
      </div>
    </div>
  );
};

export default MagazineReaderPage;