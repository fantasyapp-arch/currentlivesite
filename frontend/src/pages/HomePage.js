import React from 'react';
import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';
import { ArrowRight, Clock, User, Play, Star, Calendar } from 'lucide-react';
import { useArticles } from '../hooks/useArticles';
import { formatDateShort } from '../utils/formatters';
import ImageCarousel from '../components/ImageCarousel';

const HomePage = () => {
  // Fetch real articles from database
  const { data: articles = [], isLoading } = useArticles({ limit: 20 });

  // Helper function to get article route
  const getArticleRoute = (article) => {
    const slug = article.slug;
    // Use dedicated routes for our integrated articles
    if (slug === 'atlantis-the-palm-dubai') return '/atlantis-the-palm-dubai';
    if (slug === 'celini-food-review-mumbai') return '/celini-food-review-mumbai';
    if (slug === 'scottish-leader-whiskey-review') return '/scottish-leader-whiskey-review';
    if (slug === 'when-in-france-travel-destinations') return '/when-in-france-travel-destinations';
    if (slug === 'sustainable-travel-conscious-guide') return '/sustainable-travel-conscious-guide';
    if (slug === 'perfect-suit-guide-men-corporate-dressing') return '/perfect-suit-guide-men-corporate-dressing';
    if (slug === 'oscars-2022-best-dressed-fashion-red-carpet') return '/oscars-2022-best-dressed-fashion-red-carpet';
    if (slug === 'sunseeker-65-sport-luxury-yacht-review') return '/sunseeker-65-sport-luxury-yacht-review';
    if (slug === 'double-wristing-smartwatch-traditional-watch-trend') return '/double-wristing-smartwatch-traditional-watch-trend';
    if (slug === 'aastha-gill-buzz-queen-bollywood-singer-interview') return '/aastha-gill-buzz-queen-bollywood-singer-interview';
    return `/article/${slug}`;
  };

  // Filter articles by category
  const fashionArticles = articles.filter(article => article.category === 'fashion');
  const technologyArticles = articles.filter(article => article.category === 'technology');
  const travelArticles = articles.filter(article => article.category === 'travel');
  const peopleArticles = articles.filter(article => article.category === 'people');
  const luxuryArticles = articles.filter(article => article.category === 'luxury');
  const foodArticles = articles.filter(article => article.category === 'food');

  // Select hero article (Sunseeker yacht as in your live website)
  const heroArticle = luxuryArticles.find(article => article.slug?.includes('sunseeker')) || luxuryArticles[0] || articles[0];

  if (isLoading) {
    return (
      <div className="min-h-screen bg-white flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-gray-900 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading premium content...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-white">
      {/* IMAGE CAROUSEL */}
      <ImageCarousel />

      {/* HERO SECTION - Sunseeker Yacht (matching your live site) */}
      {heroArticle && (
        <section className="bg-white py-12">
          <div className="max-w-6xl mx-auto px-6">
            <div className="grid lg:grid-cols-2 gap-8 items-center">
              {/* Content Column */}
              <motion.div
                initial={{ opacity: 0, x: -30 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.8 }}
                className="order-2 lg:order-1"
              >
                <div className="mb-3">
                  <span className="bg-black text-white px-3 py-1 text-xs font-medium uppercase tracking-wide">
                    {heroArticle.subcategory || heroArticle.category}
                  </span>
                </div>
                <h1 className="text-2xl lg:text-3xl font-serif font-bold text-gray-900 mb-4 leading-tight">
                  {heroArticle.title}
                </h1>
                <p className="text-gray-600 leading-relaxed mb-6">
                  {heroArticle.dek || heroArticle.excerpt || (heroArticle.body && heroArticle.body.substring(0, 150) + '...')}
                </p>
                <div className="flex items-center gap-4 text-xs text-gray-500 mb-6">
                  <span className="flex items-center">
                    <User className="h-3 w-3 mr-1" />
                    {heroArticle.author_name}
                  </span>
                  <span className="flex items-center">
                    <Calendar className="h-3 w-3 mr-1" />
                    {heroArticle.published_at ? formatDateShort(heroArticle.published_at) : 'Today'}
                  </span>
                  <span className="flex items-center">
                    <Clock className="h-3 w-3 mr-1" />
                    {heroArticle.reading_time || 5} min
                  </span>
                </div>
                <Link
                  to={getArticleRoute(heroArticle)}
                  className="inline-flex items-center bg-gray-900 hover:bg-gray-800 text-white px-6 py-3 font-medium transition-colors group text-sm"
                >
                  Read Article
                  <ArrowRight className="ml-2 h-3 w-3 group-hover:translate-x-1 transition-transform" />
                </Link>
              </motion.div>

              {/* Image Column */}
              <motion.div
                initial={{ opacity: 0, x: 30 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.8, delay: 0.2 }}
                className="order-1 lg:order-2"
              >
                <img 
                  src={heroArticle.hero_image}
                  alt={heroArticle.title}
                  className="w-full h-64 lg:h-80 object-cover"
                  onError={(e) => {
                    e.target.src = 'https://images.unsplash.com/photo-1559839049-2b350c4284cb?w=800&h=600&fit=crop&crop=faces,center&auto=format&q=90';
                  }}
                />
              </motion.div>
            </div>
          </div>
        </section>
      )}

      {/* FASHION SECTION */}
      {fashionArticles.length > 0 && (
        <section className="bg-gray-50 py-16">
          <div className="max-w-6xl mx-auto px-6">
            <div className="mb-12">
              <h2 className="text-3xl font-serif font-bold text-gray-900 mb-4">Fashion</h2>
              <p className="text-gray-600 text-lg">Style, trends, and designer insights</p>
            </div>
            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-3 md:gap-4">
              {fashionArticles.slice(0, 4).map((article, index) => (
                <motion.article
                  key={article.id}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.6, delay: index * 0.1 }}
                  className="bg-white overflow-hidden hover:shadow-lg transition-all duration-300 group"
                >
                  <Link to={getArticleRoute(article)}>
                    <div className="relative">
                      <img
                        src={article.hero_image}
                        alt={article.title}
                        className="w-full h-32 object-contain bg-gray-50 group-hover:scale-102 transition-transform duration-300"
                        onError={(e) => {
                          e.target.src = 'https://images.unsplash.com/photo-1613909671501-f9678ffc1d33?w=400&h=300&fit=crop&crop=faces,center&auto=format&q=80';
                        }}
                      />
                      <div className="absolute top-2 left-2">
                        <span className="bg-black text-white px-2 py-1 text-xs font-medium uppercase tracking-wide">
                          {article.subcategory}
                        </span>
                      </div>
                    </div>
                    <div className="p-3">
                      <h3 className="text-sm font-serif font-bold text-gray-900 mb-2 group-hover:text-gray-600 transition-colors line-clamp-2">
                        {article.title}
                      </h3>
                      <p className="text-gray-600 text-xs mb-2 leading-relaxed line-clamp-2">
                        {article.body.substring(0, 80)}...
                      </p>
                      <div className="flex items-center justify-between text-xs text-gray-500">
                        <span>{article.author_name}</span>
                        <span>{formatDateShort(article.published_at)}</span>
                      </div>
                    </div>
                  </Link>
                </motion.article>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* TECHNOLOGY SECTION */}
      {technologyArticles.length > 0 && (
        <section className="bg-white py-16">
          <div className="max-w-6xl mx-auto px-6">
            <div className="mb-12">
              <h2 className="text-3xl font-serif font-bold text-gray-900 mb-4">Technology</h2>
              <p className="text-gray-600 text-lg">Innovation, gadgets, and the future of luxury tech</p>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3 md:gap-4">
              {technologyArticles.slice(0, 3).map((article, index) => (
                <motion.article
                  key={article.id}
                  initial={{ opacity: 0, x: index % 2 === 0 ? -20 : 20 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ duration: 0.6, delay: index * 0.2 }}
                  className="bg-white border border-gray-100 overflow-hidden hover:shadow-lg transition-all duration-300 group"
                >
                  <Link to={getArticleRoute(article)}>
                    <div className="relative">
                      <img
                        src={article.hero_image}
                        alt={article.title}
                        className="w-full h-32 object-contain bg-gray-50 group-hover:scale-102 transition-transform duration-300"
                        onError={(e) => {
                          e.target.src = 'https://images.unsplash.com/photo-1604242692760-2f7b0c26856d?w=400&h=300&fit=crop&crop=faces,center&auto=format&q=80';
                        }}
                      />
                      <div className="absolute top-2 left-2">
                        <span className="bg-black text-white px-2 py-1 text-xs font-medium uppercase tracking-wide">
                          {article.subcategory}
                        </span>
                      </div>
                    </div>
                    <div className="p-3">
                      <h3 className="text-sm font-serif font-bold text-gray-900 mb-2 group-hover:text-gray-600 transition-colors line-clamp-2">
                        {article.title}
                      </h3>
                      <p className="text-gray-600 text-xs mb-2 leading-relaxed line-clamp-2">
                        {article.body.substring(0, 80)}...
                      </p>
                      <div className="flex items-center justify-between text-xs text-gray-500">
                        <span>{article.author_name}</span>
                        <span>{article.reading_time} min</span>
                      </div>
                    </div>
                  </Link>
                </motion.article>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* TRAVEL SECTION */}
      {travelArticles.length > 0 && (
        <section className="bg-gray-50 py-16">
          <div className="max-w-6xl mx-auto px-6">
            <div className="mb-12">
              <h2 className="text-3xl font-serif font-bold text-gray-900 mb-4">Travel</h2>
              <p className="text-gray-600 text-lg">Premium destinations and luxury experiences</p>
            </div>
            <div className="grid grid-cols-2 md:grid-cols-2 lg:grid-cols-4 gap-3 md:gap-4">
              {travelArticles.slice(0, 4).map((article, index) => (
                <motion.article
                  key={article.id}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.6, delay: index * 0.2 }}
                  className="bg-white overflow-hidden hover:shadow-lg transition-all duration-300 group"
                >
                  <Link to={getArticleRoute(article)} className="block">
                    <div className="relative">
                      <img
                        src={article.hero_image}
                        alt={article.title}
                        className="w-full h-32 object-contain bg-gray-50 group-hover:scale-102 transition-transform duration-300"
                        onError={(e) => {
                          e.target.src = 'https://images.unsplash.com/photo-1488646953014-85cb44e25828?w=400&h=300&fit=crop&crop=faces,center&auto=format&q=80';
                        }}
                      />
                      <div className="absolute top-2 left-2">
                        <span className="bg-black text-white px-2 py-1 text-xs font-medium uppercase tracking-wide">
                          {article.subcategory}
                        </span>
                      </div>
                    </div>
                    <div className="p-3">
                      <h3 className="text-sm font-serif font-bold text-gray-900 mb-2 group-hover:text-gray-600 transition-colors line-clamp-2">
                        {article.title}
                      </h3>
                      <p className="text-gray-600 text-xs mb-2 leading-relaxed line-clamp-2">
                        {article.body.substring(0, 80)}...
                      </p>
                      <div className="flex items-center justify-between text-xs text-gray-500">
                        <span>{article.author_name}</span>
                        <span>{article.reading_time} min</span>
                      </div>
                    </div>
                  </Link>
                </motion.article>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* PEOPLE SECTION */}
      {peopleArticles.length > 0 && (
        <section className="bg-white py-16">
          <div className="max-w-6xl mx-auto px-6">
            <div className="mb-12">
              <h2 className="text-3xl font-serif font-bold text-gray-900 mb-4">People</h2>
              <p className="text-gray-600 text-lg">Exclusive interviews and celebrity profiles</p>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3 md:gap-4">
              {peopleArticles.slice(0, 3).map((article, index) => (
                <motion.article
                  key={article.id}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.6, delay: index * 0.2 }}
                  className="bg-white border border-gray-100 overflow-hidden hover:shadow-lg transition-all duration-300 group"
                >
                  <Link to={getArticleRoute(article)}>
                    <div className="relative">
                      <img
                        src={article.hero_image}
                        alt={article.title}
                        className="w-full h-32 object-contain bg-gray-50 group-hover:scale-102 transition-transform duration-300"
                        onError={(e) => {
                          e.target.src = 'https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400&h=300&fit=crop&crop=faces,center&auto=format&q=80';
                        }}
                      />
                      <div className="absolute top-2 left-2">
                        <span className="bg-black text-white px-2 py-1 text-xs font-medium uppercase tracking-wide">
                          {article.subcategory}
                        </span>
                      </div>
                    </div>
                    <div className="p-3">
                      <h3 className="text-sm font-serif font-bold text-gray-900 mb-2 group-hover:text-gray-600 transition-colors line-clamp-2">
                        {article.title}
                      </h3>
                      <p className="text-gray-600 text-xs mb-2 leading-relaxed line-clamp-2">
                        {article.body.substring(0, 80)}...
                      </p>
                      <div className="flex items-center justify-between text-xs text-gray-500">
                        <span>{article.author_name}</span>
                        <span>{formatDateShort(article.published_at)}</span>
                      </div>
                    </div>
                  </Link>
                </motion.article>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* FOOD & LIFESTYLE SECTION */}
      {foodArticles.length > 0 && (
        <section className="bg-gray-50 py-16">
          <div className="max-w-6xl mx-auto px-6">
            <div className="mb-12">
              <h2 className="text-3xl font-serif font-bold text-gray-900 mb-4">Food & Lifestyle</h2>
              <p className="text-gray-600 text-lg">Culinary experiences and luxury dining</p>
            </div>
            <div className="grid grid-cols-2 md:grid-cols-2 lg:grid-cols-4 gap-3 md:gap-4">
              {foodArticles.slice(0, 4).map((article, index) => (
                <motion.article
                  key={article.id}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.6, delay: index * 0.1 }}
                  className="bg-white overflow-hidden hover:shadow-lg transition-all duration-300 group"
                >
                  <Link to={getArticleRoute(article)}>
                    <div className="relative">
                      <img
                        src={article.hero_image}
                        alt={article.title}
                        className="w-full h-32 object-contain bg-gray-50 group-hover:scale-102 transition-transform duration-300"
                        onError={(e) => {
                          e.target.src = 'https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=400&h=300&fit=crop&crop=faces,center&auto=format&q=80';
                        }}
                      />
                      <div className="absolute top-2 left-2">
                        <span className="bg-black text-white px-2 py-1 text-xs font-medium uppercase tracking-wide">
                          {article.subcategory}
                        </span>
                      </div>
                    </div>
                    <div className="p-3">
                      <h3 className="text-sm font-serif font-bold text-gray-900 mb-2 group-hover:text-gray-600 transition-colors line-clamp-2">
                        {article.title}
                      </h3>
                      <p className="text-gray-600 text-xs mb-2 leading-relaxed line-clamp-2">
                        {article.body.substring(0, 80)}...
                      </p>
                      <div className="flex items-center justify-between text-xs text-gray-500">
                        <span>{article.author_name}</span>
                        <span>{formatDateShort(article.published_at)}</span>
                      </div>
                    </div>
                  </Link>
                </motion.article>
              ))}
            </div>
          </div>
        </section>
      )}

      {/* FEATURED ARTICLES SECTION */}
      <section className="bg-gray-900 py-16">
        <div className="max-w-6xl mx-auto px-6">
          <div className="mb-12">
            <h2 className="text-3xl font-serif font-bold text-white mb-4">Featured Stories</h2>
            <p className="text-gray-300 text-lg">Exclusive content and premium experiences</p>
          </div>
          <div className="grid md:grid-cols-3 gap-8">
            {[...fashionArticles, ...travelArticles, ...peopleArticles].slice(0, 3).map((article, index) => (
              <motion.div
                key={article.id}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.1 }}
                className="relative group cursor-pointer"
              >
                <Link to={getArticleRoute(article)}>
                  <div className="relative overflow-hidden rounded-lg bg-gray-100">
                    <img
                      src={article.hero_image}
                      alt={article.title}
                      className="w-full h-48 object-contain bg-gray-50 group-hover:scale-105 transition-transform duration-300"
                      onError={(e) => {
                        e.target.src = 'https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800&h=600&fit=crop&crop=faces,center&auto=format&q=80';
                      }}
                    />
                    <div className="absolute inset-0 bg-black bg-opacity-40 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity">
                      <ArrowRight className="h-8 w-8 text-white" />
                    </div>
                    <div className="absolute bottom-4 right-4 bg-black bg-opacity-70 text-white px-2 py-1 rounded text-sm">
                      {article.reading_time} min
                    </div>
                  </div>
                  <div className="mt-4">
                    <span className="inline-block bg-gray-800 text-gray-300 px-3 py-1 rounded-full text-xs font-medium uppercase tracking-wide mb-2">
                      {article.category}
                    </span>
                    <h3 className="text-lg font-semibold text-white group-hover:text-gray-300 transition-colors">
                      {article.title}
                    </h3>
                  </div>
                </Link>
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