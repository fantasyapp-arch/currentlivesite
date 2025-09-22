import React from 'react';
import { Link } from 'react-router-dom';
import { ArrowRight, Play, TrendingUp, Award, Clock, Eye, Crown, Sparkles, Star, Zap } from 'lucide-react';
import { motion } from 'framer-motion';

// Hooks
import { useFeaturedArticles, useTrendingArticles, useCategoryArticles } from '../hooks/useArticles';
import { formatDateShort, formatReadingTime } from '../utils/formatters';

const HomePage = () => {
  const { data: featuredArticles = [] } = useFeaturedArticles();
  const { data: trendingArticles = [] } = useTrendingArticles();
  
  // Load articles from categories for GQ India-style sections
  const { data: fashionArticles = [] } = useCategoryArticles('fashion', { limit: 6 });
  const { data: techArticles = [] } = useCategoryArticles('technology', { limit: 4 });
  const { data: businessArticles = [] } = useCategoryArticles('business', { limit: 4 });
  const { data: travelArticles = [] } = useCategoryArticles('travel', { limit: 4 });

  // Premium Article Card Component for GQ India Style
  const PremiumCard = ({ article, layout = 'standard', index = 0 }) => {
    if (layout === 'hero') {
      return (
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: index * 0.15 }}
        >
          <Link to={`/article/${article.slug || article.id}`} className="group relative overflow-hidden rounded-3xl bg-white shadow-2xl hover:shadow-3xl transition-all duration-700 transform hover:-translate-y-2 block">
            <div className="relative overflow-hidden">
              <img
                src={article.hero_image}
                alt={article.title}
                className="w-full h-[500px] lg:h-[650px] object-cover group-hover:scale-110 transition-transform duration-1000"
                onError={(e) => {
                  e.target.src = 'https://images.unsplash.com/photo-1559839049-2b350c4284cb?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80';
                }}
              />
              <div className="absolute inset-0 bg-gradient-to-t from-black/95 via-black/40 to-transparent"></div>
              
              {/* Premium Badge */}
              {article.is_premium && (
                <div className="absolute top-6 right-6 z-30">
                  <span className="bg-gradient-to-r from-gold-400 to-gold-600 text-black px-4 py-2 rounded-full text-sm font-black flex items-center shadow-xl">
                    <Crown className="h-4 w-4 mr-2" />
                    Premium
                  </span>
                </div>
              )}

              {/* Content Overlay */}
              <div className="absolute bottom-0 left-0 right-0 p-8 lg:p-12 z-20">
                <div className="max-w-5xl">
                  <span className="inline-flex items-center bg-blue-600 text-white px-6 py-3 rounded-full text-sm font-bold mb-6 uppercase tracking-wider shadow-lg">
                    {article.category || 'Featured'}
                  </span>
                  
                  <h1 className="text-4xl lg:text-6xl font-black leading-tight mb-6 font-serif text-white">
                    {article.title}
                  </h1>
                  
                  {article.body && (
                    <p className="text-xl lg:text-2xl text-white/95 mb-8 leading-relaxed font-light max-w-4xl">
                      {article.body.substring(0, 200)}...
                    </p>
                  )}
                  
                  <div className="flex flex-wrap items-center gap-8 text-white/90 text-lg">
                    <span className="font-bold text-xl">By {article.author_name}</span>
                    <span className="text-lg">{formatDateShort(article.published_at)}</span>
                    <span className="flex items-center bg-white/20 px-4 py-2 rounded-full">
                      <Clock className="h-5 w-5 mr-2" />
                      {formatReadingTime(article.reading_time)}
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </Link>
        </motion.div>
      );
    }

    return (
      <motion.div
        initial={{ opacity: 0, y: 30 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.8, delay: index * 0.15 }}
      >
        <Link to={`/article/${article.slug || article.id}`} className="group relative overflow-hidden rounded-2xl bg-gradient-to-br from-white to-gray-50 shadow-xl hover:shadow-2xl transition-all duration-500 transform hover:-translate-y-3 border border-gray-100 block">
          <div className="relative overflow-hidden">
            <img
              src={article.hero_image}
              alt={article.title}
              className="w-full h-64 lg:h-72 object-cover group-hover:scale-105 transition-transform duration-600"
              onError={(e) => {
                e.target.src = 'https://images.unsplash.com/photo-1613909671501-f9678ffc1d33?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80';
              }}
            />
            
            {article.is_premium && (
              <div className="absolute top-4 right-4">
                <span className="bg-gold-500 text-black px-3 py-1 rounded-full text-xs font-bold flex items-center">
                  <Crown className="h-3 w-3 mr-1" />
                  Premium
                </span>
              </div>
            )}
          </div>

          <div className="p-6 lg:p-8">
            <span className="inline-flex items-center bg-blue-100 text-blue-800 px-4 py-2 rounded-full text-sm font-bold mb-4 uppercase tracking-wider">
              {article.category || 'Article'}
            </span>
            
            <h3 className="text-xl lg:text-2xl font-bold text-gray-900 mb-4 leading-tight font-serif group-hover:text-blue-600 transition-colors">
              {article.title}
            </h3>
            
            {article.body && (
              <p className="text-gray-700 mb-5 leading-relaxed line-clamp-2">
                {article.body.substring(0, 150)}...
              </p>
            )}
            
            <div className="flex items-center justify-between text-sm text-gray-500">
              <span className="font-semibold">By {article.author_name}</span>
              <span>{formatDateShort(article.published_at)}</span>
            </div>
          </div>
        </Link>
      </motion.div>
    );
  };

  return (
    <div className="min-h-screen bg-white">
      {/* HERO SECTION */}
      <section className="relative bg-white">
        <div className="max-w-6xl mx-auto px-6 py-12">
          <div className="grid lg:grid-cols-2 gap-12 items-center">
            {/* Hero Content */}
            <motion.div 
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6 }}
              className="space-y-6"
            >
              <div className="inline-block bg-gray-100 text-gray-800 px-4 py-2 rounded-full text-sm font-medium uppercase tracking-wide">
                {heroArticle.category}
              </div>
              <h1 className="text-4xl lg:text-5xl font-serif font-bold text-gray-900 leading-tight">
                {heroArticle.title}
              </h1>
              <p className="text-xl text-gray-600 leading-relaxed">
                {heroArticle.excerpt}
              </p>
              <div className="flex items-center space-x-6 text-sm text-gray-500">
                <span className="flex items-center">
                  <User className="h-4 w-4 mr-2" />
                  {heroArticle.author}
                </span>
                <span className="flex items-center">
                  <Calendar className="h-4 w-4 mr-2" />
                  {heroArticle.date}
                </span>
                <span className="flex items-center">
                  <Clock className="h-4 w-4 mr-2" />
                  {heroArticle.readTime}
                </span>
              </div>
              <Link 
                to="/article/hero-article"
                className="inline-flex items-center text-gray-900 font-semibold hover:text-gray-600 transition-colors"
              >
                Read Article
                <ArrowRight className="h-4 w-4 ml-2" />
              </Link>
            </motion.div>

            {/* Hero Image */}
            <motion.div 
              initial={{ opacity: 0, scale: 0.95 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.6, delay: 0.2 }}
              className="relative"
            >
              <img 
                src={heroArticle.image}
                alt={heroArticle.title}
                className="w-full h-96 lg:h-[500px] object-cover rounded-lg shadow-lg"
              />
            </motion.div>
          </div>
        </div>
      </section>

      {/* FASHION SECTION */}
      <section className="bg-gray-50 py-16">
        <div className="max-w-6xl mx-auto px-6">
          <div className="mb-12">
            <h2 className="text-3xl font-serif font-bold text-gray-900 mb-4">Fashion</h2>
            <p className="text-gray-600 text-lg">Style, trends, and designer insights</p>
          </div>
          
          <div className="grid md:grid-cols-3 gap-8">
            {fashionArticles.map((article, index) => (
              <motion.article 
                key={index}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.1 }}
                className="bg-white rounded-lg overflow-hidden shadow-sm hover:shadow-md transition-shadow group"
              >
                <div className="relative">
                  <img 
                    src={article.image}
                    alt={article.title}
                    className="w-full h-48 object-cover group-hover:scale-105 transition-transform duration-300"
                  />
                </div>
                <div className="p-6">
                  <h3 className="text-xl font-serif font-bold text-gray-900 mb-3 group-hover:text-gray-600 transition-colors">
                    {article.title}
                  </h3>
                  <p className="text-gray-600 mb-4 leading-relaxed">
                    {article.excerpt}
                  </p>
                  <div className="flex items-center justify-between text-sm text-gray-500">
                    <span>{article.author}</span>
                    <span>{article.date}</span>
                  </div>
                </div>
              </motion.article>
            ))}
          </div>
        </div>
      </section>

      {/* WATCHES SECTION */}
      <section className="bg-white py-16">
        <div className="max-w-6xl mx-auto px-6">
          <div className="mb-12">
            <h2 className="text-3xl font-serif font-bold text-gray-900 mb-4">Watches</h2>
            <p className="text-gray-600 text-lg">Luxury timepieces and horological excellence</p>
          </div>
          
          <div className="grid md:grid-cols-2 gap-8">
            {watchesArticles.map((article, index) => (
              <motion.article 
                key={index}
                initial={{ opacity: 0, x: index % 2 === 0 ? -20 : 20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.6, delay: index * 0.2 }}
                className="bg-white border border-gray-200 rounded-lg overflow-hidden hover:shadow-lg transition-shadow group"
              >
                <div className="md:flex">
                  <div className="md:w-1/2">
                    <img 
                      src={article.image}
                      alt={article.title}
                      className="w-full h-48 md:h-full object-cover group-hover:scale-105 transition-transform duration-300"
                    />
                  </div>
                  <div className="md:w-1/2 p-6">
                    <h3 className="text-xl font-serif font-bold text-gray-900 mb-3 group-hover:text-gray-600 transition-colors">
                      {article.title}
                    </h3>
                    <p className="text-gray-600 mb-4 leading-relaxed">
                      {article.excerpt}
                    </p>
                    <div className="flex items-center justify-between text-sm text-gray-500">
                      <span>{article.author}</span>
                      <span>{article.readTime}</span>
                    </div>
                  </div>
                </div>
              </motion.article>
            ))}
          </div>
        </div>
      </section>

      {/* LUXURY TRAVEL SECTION */}
      <section className="bg-gray-50 py-16">
        <div className="max-w-6xl mx-auto px-6">
          <div className="mb-12">
            <h2 className="text-3xl font-serif font-bold text-gray-900 mb-4">Luxury Travel</h2>
            <p className="text-gray-600 text-lg">Premium destinations and luxury experiences</p>
          </div>
          
          <div className="grid md:grid-cols-2 gap-8">
            {lifestyleArticles.map((article, index) => (
              <motion.article 
                key={index}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.2 }}
                className="bg-white rounded-lg overflow-hidden shadow-sm hover:shadow-md transition-shadow group"
              >
                <Link to={article.slug === 'atlantis-the-palm-dubai' ? '/atlantis-the-palm-dubai' : (article.slug ? `/article/${article.slug}` : '#')} className="block">
                  <div className="relative">
                    <img 
                      src={article.image}
                      alt={article.title}
                      className="w-full h-64 object-cover group-hover:scale-105 transition-transform duration-300"
                    />
                    {article.category && (
                      <div className="absolute top-4 left-4">
                        <span className="bg-blue-600 text-white px-3 py-1 rounded-full text-xs font-semibold uppercase tracking-wide">
                          {article.category}
                        </span>
                      </div>
                    )}
                  </div>
                  <div className="p-6">
                    <h3 className="text-2xl font-serif font-bold text-gray-900 mb-3 group-hover:text-gray-600 transition-colors">
                      {article.title}
                    </h3>
                    <p className="text-gray-600 mb-4 leading-relaxed">
                      {article.excerpt}
                    </p>
                    <div className="flex items-center justify-between text-sm text-gray-500">
                      <span>{article.author}</span>
                      <span>{article.readTime}</span>
                    </div>
                  </div>
                </Link>
              </motion.article>
            ))}
          </div>
        </div>
      </section>

      {/* CULTURE SECTION */}
      <section className="bg-white py-16">
        <div className="max-w-6xl mx-auto px-6">
          <div className="mb-12">
            <h2 className="text-3xl font-serif font-bold text-gray-900 mb-4">Culture</h2>
            <p className="text-gray-600 text-lg">Arts, entertainment, and cultural insights</p>
          </div>
          
          <div className="grid md:grid-cols-2 gap-8">
            {cultureArticles.map((article, index) => (
              <motion.article 
                key={index}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.2 }}
                className="bg-white border border-gray-200 rounded-lg overflow-hidden hover:shadow-lg transition-shadow group"
              >
                <div className="relative">
                  <img 
                    src={article.image}
                    alt={article.title}
                    className="w-full h-48 object-cover group-hover:scale-105 transition-transform duration-300"
                  />
                </div>
                <div className="p-6">
                  <h3 className="text-xl font-serif font-bold text-gray-900 mb-3 group-hover:text-gray-600 transition-colors">
                    {article.title}
                  </h3>
                  <p className="text-gray-600 mb-4 leading-relaxed">
                    {article.excerpt}
                  </p>
                  <div className="flex items-center justify-between text-sm text-gray-500">
                    <span>{article.author}</span>
                    <span>{article.readTime}</span>
                  </div>
                </div>
              </motion.article>
            ))}
          </div>
        </div>
      </section>

      {/* VIDEOS SECTION */}
      <section className="bg-gray-900 py-16">
        <div className="max-w-6xl mx-auto px-6">
          <div className="mb-12">
            <h2 className="text-3xl font-serif font-bold text-white mb-4">Videos</h2>
            <p className="text-gray-300 text-lg">Premium video content and exclusive interviews</p>
          </div>
          
          <div className="grid md:grid-cols-3 gap-8">
            {videoContent.map((video, index) => (
              <motion.div 
                key={index}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.1 }}
                className="relative group cursor-pointer"
              >
                <div className="relative overflow-hidden rounded-lg">
                  <img 
                    src={video.thumbnail}
                    alt={video.title}
                    className="w-full h-48 object-cover group-hover:scale-105 transition-transform duration-300"
                  />
                  <div className="absolute inset-0 bg-black bg-opacity-40 flex items-center justify-center">
                    <Play className="h-12 w-12 text-white opacity-80 group-hover:opacity-100 transition-opacity" />
                  </div>
                  <div className="absolute bottom-4 right-4 bg-black bg-opacity-70 text-white px-2 py-1 rounded text-sm">
                    {video.duration}
                  </div>
                </div>
                <div className="mt-4">
                  <span className="inline-block bg-gray-800 text-gray-300 px-3 py-1 rounded-full text-xs font-medium uppercase tracking-wide mb-2">
                    {video.category}
                  </span>
                  <h3 className="text-lg font-semibold text-white group-hover:text-gray-300 transition-colors">
                    {video.title}
                  </h3>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* NEWSLETTER SECTION */}
      <section className="bg-white py-16 border-t border-gray-200">
        <div className="max-w-4xl mx-auto px-6 text-center">
          <h2 className="text-3xl font-serif font-bold text-gray-900 mb-4">
            Stay Updated with Just Urbane
          </h2>
          <p className="text-xl text-gray-600 mb-8">
            Get the latest in luxury lifestyle, fashion, and culture delivered to your inbox
          </p>
          <div className="flex max-w-md mx-auto">
            <input 
              type="email"
              placeholder="Enter your email address"
              className="flex-1 px-4 py-3 border border-gray-300 rounded-l-lg focus:outline-none focus:ring-2 focus:ring-gray-900 focus:border-transparent"
            />
            <button className="bg-gray-900 text-white px-6 py-3 rounded-r-lg hover:bg-gray-800 transition-colors font-semibold">
              Subscribe
            </button>
          </div>
        </div>
      </section>
    </div>
  );
};

export default HomePage;