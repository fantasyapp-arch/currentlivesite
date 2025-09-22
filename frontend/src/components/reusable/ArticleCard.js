import React from 'react';
import { motion } from 'framer-motion';

/**
 * Reusable Article Card Component
 * Features:
 * - Proper image fitting (object-contain for no cropping)
 * - Responsive design
 * - Hover animations
 * - Category badges
 * - Reading time indicator
 * - Author information
 * - Flexible layouts (horizontal/vertical)
 */
const ArticleCard = ({ 
  article,
  layout = "vertical", // "vertical" or "horizontal"
  size = "medium", // "small", "medium", "large"
  showCategory = true,
  showAuthor = true,
  showReadingTime = true,
  showExcerpt = true,
  onClick,
  className = ""
}) => {
  if (!article) return null;

  const {
    title,
    dek,
    hero_image,
    category,
    author_name,
    reading_time,
    published_at,
    slug
  } = article;

  // Size configurations
  const sizeConfig = {
    small: {
      container: "max-w-sm",
      image: "h-48",
      title: "text-lg",
      excerpt: "text-sm",
      padding: "p-4"
    },
    medium: {
      container: "max-w-md",
      image: "h-56",
      title: "text-xl",
      excerpt: "text-sm",
      padding: "p-5"
    },
    large: {
      container: "max-w-lg",
      image: "h-64",
      title: "text-2xl",
      excerpt: "text-base",
      padding: "p-6"
    }
  };

  const config = sizeConfig[size] || sizeConfig.medium;

  // Layout configurations
  const isHorizontal = layout === "horizontal";

  const handleClick = () => {
    if (onClick) {
      onClick(article);
    }
  };

  // Category color mapping
  const getCategoryColor = (category) => {
    const colors = {
      fashion: "bg-pink-500",
      technology: "bg-blue-500",
      travel: "bg-green-500",
      food: "bg-orange-500",
      luxury: "bg-purple-500",
      people: "bg-red-500",
      lifestyle: "bg-teal-500"
    };
    return colors[category?.toLowerCase()] || "bg-gray-500";
  };

  const formatDate = (dateString) => {
    try {
      return new Date(dateString).toLocaleDateString('en-US', {
        month: 'short',
        day: 'numeric',
        year: 'numeric'
      });
    } catch {
      return '';
    }
  };

  return (
    <motion.article
      whileHover={{ y: -5, scale: 1.02 }}
      transition={{ duration: 0.3, ease: "easeOut" }}
      className={`
        bg-white rounded-lg shadow-lg overflow-hidden cursor-pointer
        hover:shadow-xl transition-all duration-300
        ${isHorizontal ? 'flex' : 'flex flex-col'}
        ${isHorizontal ? 'max-w-2xl' : config.container}
        ${className}
      `}
      onClick={handleClick}
    >
      {/* Image Container */}
      <div className={`
        relative overflow-hidden
        ${isHorizontal ? 'w-1/2 flex-shrink-0' : 'w-full'}
        ${isHorizontal ? 'h-full' : config.image}
      `}>
        {hero_image ? (
          <img
            src={hero_image}
            alt={title}
            className="w-full h-full object-contain transition-transform duration-500 hover:scale-105"
            style={{
              backgroundColor: '#f8f9fa' // Light background for better contrast
            }}
            loading="lazy"
          />
        ) : (
          <div className="w-full h-full bg-gradient-to-br from-gray-200 to-gray-300 flex items-center justify-center">
            <svg className="w-12 h-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
            </svg>
          </div>
        )}

        {/* Category Badge */}
        {showCategory && category && (
          <div className="absolute top-3 left-3">
            <span className={`
              px-3 py-1 text-xs font-semibold text-white rounded-full uppercase tracking-wider
              ${getCategoryColor(category)}
            `}>
              {category}
            </span>
          </div>
        )}
      </div>

      {/* Content Container */}
      <div className={`
        ${config.padding} flex flex-col justify-between
        ${isHorizontal ? 'w-1/2' : 'flex-grow'}
      `}>
        {/* Header */}
        <div className="flex-grow">
          <h3 className={`
            font-bold text-gray-900 mb-2 line-clamp-2
            hover:text-blue-600 transition-colors duration-200
            ${config.title}
          `}>
            {title}
          </h3>

          {/* Excerpt */}
          {showExcerpt && dek && (
            <p className={`
              text-gray-600 mb-4 line-clamp-3
              ${config.excerpt}
            `}>
              {dek}
            </p>
          )}
        </div>

        {/* Footer */}
        <div className="flex items-center justify-between text-sm text-gray-500 mt-auto">
          <div className="flex items-center space-x-3">
            {/* Author */}
            {showAuthor && author_name && (
              <span className="font-medium">
                {author_name}
              </span>
            )}

            {/* Reading Time */}
            {showReadingTime && reading_time && (
              <span className="flex items-center">
                <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                {reading_time} min read
              </span>
            )}
          </div>

          {/* Published Date */}
          {published_at && (
            <span className="text-xs">
              {formatDate(published_at)}
            </span>
          )}
        </div>
      </div>
    </motion.article>
  );
};

export default ArticleCard;