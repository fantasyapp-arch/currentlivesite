import React, { useState, useEffect } from 'react';

const ImageCarousel = () => {
  const [currentSlide, setCurrentSlide] = useState(0);
  
  const slides = [
    {
      id: 1,
      image: "https://images.unsplash.com/photo-1564013799919-ab600027ffc6?w=1920&h=400&fit=crop&crop=center&auto=format&q=90",
      alt: "Luxury Lifestyle",
      title: "Luxury Living",
      description: "Experience the finest in modern luxury"
    },
    {
      id: 2,
      image: "https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=1920&h=400&fit=crop&crop=center&auto=format&q=90",
      alt: "Fashion & Style",
      title: "Fashion Forward",
      description: "Discover the latest in high-end fashion"
    },
    {
      id: 3,
      image: "https://images.unsplash.com/photo-1518709268805-4e9042af2176?w=1920&h=400&fit=crop&crop=center&auto=format&q=90",
      alt: "Premium Technology",
      title: "Tech Innovation",
      description: "Cutting-edge technology meets luxury"
    },
    {
      id: 4,
      image: "https://images.unsplash.com/photo-1469474968028-56623f02e42e?w=1920&h=400&fit=crop&crop=center&auto=format&q=90",
      alt: "Luxury Travel",
      title: "Exclusive Destinations",
      description: "Journey to the world's most luxurious places"
    },
    {
      id: 5,
      image: "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?w=1920&h=400&fit=crop&crop=center&auto=format&q=90",
      alt: "Luxury Automotive",
      title: "Automotive Excellence",
      description: "Precision engineering meets luxury design"
    }
  ];

  // Auto-advance slides every 5 seconds
  useEffect(() => {
    const interval = setInterval(() => {
      setCurrentSlide((prev) => (prev + 1) % slides.length);
    }, 5000);

    return () => clearInterval(interval);
  }, [slides.length]);

  const goToSlide = (index) => {
    setCurrentSlide(index);
  };

  const goToPrevious = () => {
    setCurrentSlide((prev) => (prev - 1 + slides.length) % slides.length);
  };

  const goToNext = () => {
    setCurrentSlide((prev) => (prev + 1) % slides.length);
  };

  return (
    <section className="relative bg-white">
      <div className="relative h-96 overflow-hidden">
        <div className="carousel-container relative w-full h-full">
          {/* Carousel slides */}
          <div 
            className="carousel-track flex transition-transform duration-500 ease-in-out h-full"
            style={{ transform: `translateX(-${currentSlide * 100}%)` }}
          >
            {slides.map((slide, index) => (
              <div key={slide.id} className="carousel-slide flex-shrink-0 w-full h-full relative">
                <img
                  src={slide.image}
                  alt={slide.alt}
                  className="w-full h-full object-cover"
                />
                <div className="absolute inset-0 bg-black bg-opacity-40"></div>
                <div className="absolute bottom-0 left-0 right-0 p-8">
                  <h3 className="text-white text-2xl font-serif font-bold mb-2">{slide.title}</h3>
                  <p className="text-white/90 text-lg">{slide.description}</p>
                </div>
              </div>
            ))}
          </div>
          
          {/* Navigation dots */}
          <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 flex space-x-2">
            {slides.map((_, index) => (
              <button
                key={index}
                onClick={() => goToSlide(index)}
                className={`w-3 h-3 rounded-full transition-all ${
                  currentSlide === index 
                    ? 'bg-white bg-opacity-80' 
                    : 'bg-white bg-opacity-50 hover:bg-opacity-70'
                }`}
              />
            ))}
          </div>
          
          {/* Navigation arrows */}
          <button 
            onClick={goToPrevious}
            className="carousel-prev absolute left-4 top-1/2 transform -translate-y-1/2 bg-black bg-opacity-50 hover:bg-opacity-70 text-white p-2 rounded-full transition-all"
          >
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
            </svg>
          </button>
          <button 
            onClick={goToNext}
            className="carousel-next absolute right-4 top-1/2 transform -translate-y-1/2 bg-black bg-opacity-50 hover:bg-opacity-70 text-white p-2 rounded-full transition-all"
          >
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
            </svg>
          </button>
        </div>
      </div>
    </section>
  );
};

export default ImageCarousel;