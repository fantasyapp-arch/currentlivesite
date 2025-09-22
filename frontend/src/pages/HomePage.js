import React from 'react';
import { motion } from 'framer-motion';
import { Link } from 'react-router-dom';
import { ArrowRight, Clock, User, Play, Star, Calendar } from 'lucide-react';

const HomePage = () => {
  // Hero Article
  const heroArticle = {
    title: "The Art of Modern Luxury: Where Heritage Meets Innovation",
    excerpt: "Exploring how contemporary luxury brands balance traditional craftsmanship with cutting-edge innovation to create timeless masterpieces that define the future of premium lifestyle.",
    category: "Culture",
    author: "Arjun Malhotra",
    date: "Jan 15, 2025",
    readTime: "8 min read",
    image: "https://images.unsplash.com/photo-1559839049-2b350c4284cb?ixlib=rb-4.0.3&auto=format&fit=crop&w=1200&q=80"
  };

  // Featured Articles by Category
  const fashionArticles = [
    {
      title: "Timeless Elegance: The Modern Gentleman's Guide",
      excerpt: "Master the art of sophisticated dressing with essential style principles that transcend seasonal trends",
      author: "Priya Sharma",
      date: "Jan 14, 2025",
      readTime: "6 min read",
      image: "https://images.unsplash.com/photo-1613909671501-f9678ffc1d33?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
    },
    {
      title: "Milan Fashion Week: Spring 2025 Highlights",
      excerpt: "The latest collections from Italy's fashion capital showcase innovation and traditional craftsmanship",
      author: "Alessandro Rossi",
      date: "Jan 13, 2025", 
      readTime: "5 min read",
      image: "https://images.unsplash.com/photo-1591884807235-1dc6c2e148b1?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
    },
    {
      title: "Luxury Accessories: Investment Pieces That Last",
      excerpt: "Building a sophisticated wardrobe with timeless luxury accessories that retain their value",
      author: "Kavya Singh",
      date: "Jan 12, 2025",
      readTime: "7 min read",
      image: "https://images.unsplash.com/photo-1591348278863-a8fb3887e2aa?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
    }
  ];

  const watchesArticles = [
    {
      title: "Patek Philippe: The Pinnacle of Swiss Horology",
      excerpt: "Understanding what makes this manufacturer the most revered name in luxury watchmaking",
      author: "Vikram Singh",
      date: "Jan 11, 2025",
      readTime: "10 min read",
      image: "https://images.unsplash.com/photo-1604242692760-2f7b0c26856d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
    },
    {
      title: "Vintage Watch Collecting: A Beginner's Guide",
      excerpt: "How to start building a prestigious collection of vintage timepieces with confidence",
      author: "Rajesh Gupta",
      date: "Jan 10, 2025",
      readTime: "8 min read",
      image: "https://images.unsplash.com/photo-1600003014755-ba31aa59c4b6?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
    }
  ];

  const lifestyleArticles = [
    {
      title: "Atlantis The Palm: A Mythical Journey to Dubai's Crown Jewel",
      excerpt: "Experience the luxury and opulence of Dubai's most iconic resort, where myth meets reality in the heart of Palm Jumeirah",
      author: "Chahat Dalal",
      date: "July 2022",
      readTime: "8 min read",
      image: "https://customer-assets.emergentagent.com/job_slick-page-turner/artifacts/jcqtiy5s_phy2015.rst.ath.atlantiswithpalm-angle-colour-hr.jpg",
      category: "Travel",
      subcategory: "Luxury Stays",
      slug: "atlantis-the-palm-dubai"
    },
    {
      title: "The Art of Fine Dining at Home",
      excerpt: "Creating restaurant-quality culinary experiences in the comfort of your own space",
      author: "Chef Anita Sharma",
      date: "Jan 9, 2025",
      readTime: "9 min read",
      image: "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
    },
    {
      title: "Luxury Travel: Hidden Gems of 2025",
      excerpt: "Exclusive destinations that offer unparalleled experiences for the discerning traveler",
      author: "Rohit Kumar", 
      date: "Jan 8, 2025",
      readTime: "12 min read",
      image: "https://images.unsplash.com/photo-1488646953014-85cb44e25828?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
    }
  ];

  const cultureArticles = [
    {
      title: "Contemporary Art: Investment Trends 2025",
      excerpt: "Navigating the modern art market with expert insights and strategic guidance",
      author: "Dr. Maya Patel",
      date: "Jan 7, 2025",
      readTime: "11 min read", 
      image: "https://images.unsplash.com/photo-1578662996442-48f60103fc96?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
    },
    {
      title: "Opera Houses: Architectural Marvels",
      excerpt: "Exploring the world's most stunning cultural landmarks and their timeless beauty",
      author: "Isabella Martinez",
      date: "Jan 6, 2025",
      readTime: "8 min read",
      image: "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
    }
  ];

  const videoContent = [
    {
      title: "Inside Swiss Watch Manufacturing",
      duration: "15:42",
      category: "Watches",
      thumbnail: "https://images.unsplash.com/photo-1594534475808-b18fc33b045e?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80"
    },
    {
      title: "Fashion Week Runway Review",
      duration: "10:30",
      category: "Fashion",
      thumbnail: "https://images.unsplash.com/photo-1558769132-cb1aea458c5e?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80"
    },
    {
      title: "Luxury Home Design Tour",
      duration: "12:15",
      category: "Lifestyle",
      thumbnail: "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80"
    }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-white via-gray-50 to-blue-50">
      {/* GQ INDIA-STYLE HERO SECTION */}
      <section className="relative overflow-hidden">
        <div className="container mx-auto px-4 pt-8 pb-16">
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-10">
            {/* Main Hero Article */}
            {featuredArticles[0] && (
              <div className="lg:col-span-8">
                <PremiumCard 
                  article={featuredArticles[0]} 
                  layout="hero"
                  index={0}
                />
              </div>
            )}

            {/* GQ-Style Sidebar */}
            <div className="lg:col-span-4 space-y-8">
              {/* This Week Stats */}
              <motion.div 
                className="bg-gradient-to-br from-blue-600 to-blue-700 text-white rounded-2xl p-6 shadow-xl"
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.6, delay: 0.3 }}
              >
                <div className="flex items-center mb-4">
                  <Sparkles className="h-6 w-6 mr-2" />
                  <h3 className="text-lg font-bold">This Week</h3>
                </div>
                <div className="grid grid-cols-3 gap-4 text-center">
                  <div>
                    <div className="text-2xl font-black">{fashionArticles.length + techArticles.length + businessArticles.length}</div>
                    <div className="text-blue-100 text-xs">Articles</div>
                  </div>
                  <div>
                    <div className="text-2xl font-black">89K</div>
                    <div className="text-blue-100 text-xs">Readers</div>
                  </div>
                  <div>
                    <div className="text-2xl font-black">15</div>
                    <div className="text-blue-100 text-xs">Videos</div>
                  </div>
                </div>
              </motion.div>

              {/* Featured Articles */}
              {featuredArticles.slice(1, 4).map((article, index) => (
                <PremiumCard 
                  key={article.id}
                  article={article} 
                  layout="standard"
                  index={index + 1}
                />
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* GQ INDIA-STYLE CATEGORIES SHOWCASE */}
      <section className="py-20 bg-white">
        <div className="container mx-auto px-4">
          <motion.div 
            className="text-center mb-16"
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6, delay: 0.5 }}
          >
            <h2 className="text-5xl lg:text-6xl font-serif font-black text-gray-900 mb-6">
              Explore Premium Content
            </h2>
            <p className="text-2xl text-gray-600 max-w-4xl mx-auto leading-relaxed">
              Discover luxury lifestyle stories across fashion, business, technology, and travel
            </p>
          </motion.div>

          {/* GQ India-Style Category Grid */}
          <div className="grid grid-cols-2 lg:grid-cols-5 gap-6 lg:gap-8">
            {[
              { name: 'Fashion', icon: '👔', color: 'from-purple-500 to-pink-600', articles: fashionArticles.length },
              { name: 'Technology', icon: '📱', color: 'from-blue-500 to-cyan-600', articles: techArticles.length },
              { name: 'Business', icon: '💼', color: 'from-green-500 to-teal-600', articles: businessArticles.length },
              { name: 'Travel', icon: '✈️', color: 'from-orange-500 to-red-600', articles: travelArticles.length },
              { name: 'Culture', icon: '🎭', color: 'from-indigo-500 to-purple-600', articles: 12 }
            ].map((category, index) => (
              <motion.div
                key={category.name}
                initial={{ opacity: 0, scale: 0.8 }}
                animate={{ opacity: 1, scale: 1 }}
                transition={{ duration: 0.6, delay: 0.5 + index * 0.1 }}
              >
                <Link
                  to={`/category/${category.name.toLowerCase()}`}
                  className={`block bg-gradient-to-br ${category.color} rounded-3xl p-8 text-white text-center shadow-xl hover:shadow-2xl transition-all duration-500 transform hover:scale-105 hover:-translate-y-2`}
                >
                  <div className="text-6xl mb-4">{category.icon}</div>
                  <h3 className="text-2xl font-bold mb-2">{category.name}</h3>
                  <p className="text-white/90 text-sm">{category.articles} Articles</p>
                  
                  <div className="mt-4 inline-flex items-center bg-white/20 px-4 py-2 rounded-full text-sm font-medium">
                    Explore
                    <ArrowRight className="h-4 w-4 ml-2" />
                  </div>
                </Link>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* FASHION SECTION - GQ India Style */}
      {fashionArticles.length > 0 && (
        <section className="py-20 bg-gradient-to-br from-purple-50 to-pink-50">
          <div className="container mx-auto px-4">
            <motion.div 
              className="flex items-center justify-between mb-16"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: 0.8 }}
            >
              <div className="flex items-center">
                <div className="w-16 h-16 bg-gradient-to-br from-purple-500 to-pink-600 rounded-2xl flex items-center justify-center mr-6 shadow-xl">
                  <span className="text-3xl">👔</span>
                </div>
                <div>
                  <h2 className="text-5xl font-serif font-black text-gray-900 mb-3">Fashion</h2>
                  <p className="text-xl text-gray-600">Style, trends and designer collections</p>
                </div>
              </div>
              <Link
                to="/category/fashion"
                className="bg-gradient-to-r from-purple-500 to-pink-600 hover:from-purple-600 hover:to-pink-700 text-white px-8 py-4 rounded-2xl font-bold text-lg transition-all duration-300 transform hover:scale-105 shadow-xl flex items-center"
              >
                View All Fashion
                <ArrowRight className="ml-3 h-6 w-6" />
              </Link>
            </motion.div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
              {fashionArticles.slice(0, 6).map((article, index) => (
                <PremiumCard 
                  key={article.id}
                  article={article} 
                  layout="standard"
                  index={index}
                />
              ))}
            </div>
          </div>
        </section>
      )}

      {/* BUSINESS SECTION - GQ India Style */}
      {businessArticles.length > 0 && (
        <section className="py-20 bg-white">
          <div className="container mx-auto px-4">
            <motion.div 
              className="flex items-center justify-between mb-16"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6, delay: 1 }}
            >
              <div className="flex items-center">
                <div className="w-16 h-16 bg-gradient-to-br from-green-500 to-teal-600 rounded-2xl flex items-center justify-center mr-6 shadow-xl">
                  <span className="text-3xl">💼</span>
                </div>
                <div>
                  <h2 className="text-5xl font-serif font-black text-gray-900 mb-3">Business</h2>
                  <p className="text-xl text-gray-600">Success stories and business insights</p>
                </div>
              </div>
            </motion.div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
              {businessArticles.slice(0, 4).map((article, index) => (
                <PremiumCard 
                  key={article.id}
                  article={article} 
                  layout="standard"
                  index={index}
                />
              ))}
            </div>
          </div>
        </section>
      )}

      {/* PREMIUM NEWSLETTER SECTION */}
      <section className="py-20 bg-gradient-to-br from-blue-600 via-blue-700 to-indigo-800 text-white">
        <div className="container mx-auto px-4">
          <motion.div 
            className="text-center max-w-4xl mx-auto"
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 1.2 }}
          >
            <div className="inline-flex items-center bg-white/20 backdrop-blur-sm text-white px-8 py-4 rounded-full font-bold text-lg mb-8 shadow-xl">
              <Sparkles className="h-6 w-6 mr-3" />
              EXCLUSIVE ACCESS
            </div>
            
            <h2 className="text-5xl lg:text-6xl font-serif font-black mb-8 leading-tight">
              Join the Elite Circle
            </h2>
            <p className="text-2xl text-white/90 mb-12 leading-relaxed">
              Get exclusive insights, luxury lifestyle trends, and premium content delivered weekly
            </p>

            <div className="max-w-2xl mx-auto">
              <form className="flex flex-col lg:flex-row gap-6">
                <input
                  type="email"
                  placeholder="Enter your email address"
                  className="flex-1 px-8 py-5 rounded-2xl text-gray-900 border-0 focus:ring-4 focus:ring-white/30 outline-none text-xl font-medium placeholder-gray-500"
                />
                <button
                  type="submit"
                  className="bg-gradient-to-r from-yellow-400 to-orange-500 hover:from-yellow-500 hover:to-orange-600 text-black px-12 py-5 rounded-2xl font-black text-xl transition-all duration-300 transform hover:scale-105 shadow-2xl flex items-center justify-center"
                >
                  <Crown className="h-6 w-6 mr-3" />
                  Join Elite
                </button>
              </form>
            </div>
          </motion.div>
        </div>
      </section>
    </div>
  );
};

export default HomePage;