/**
 * Reusable Components JavaScript
 * Compatible with vanilla JS and PHP projects
 * No dependencies required
 */

// Global carousel management
window.carousels = window.carousels || {};

/**
 * Initialize a carousel
 * @param {string} carouselId - ID of the carousel container
 * @param {Object} options - Configuration options
 */
function initializeCarousel(carouselId, options = {}) {
    const defaults = {
        autoPlay: true,
        interval: 5000,
        pauseOnHover: true
    };
    
    const config = Object.assign({}, defaults, options);
    const carousel = document.getElementById(carouselId);
    
    if (!carousel) {
        console.error(`Carousel with ID '${carouselId}' not found`);
        return;
    }
    
    const slides = carousel.querySelectorAll('.carousel-slide');
    const dots = carousel.querySelectorAll('.carousel-dot');
    
    // Initialize carousel data
    window.carousels[carouselId] = {
        currentIndex: 0,
        totalSlides: slides.length,
        autoPlay: config.autoPlay,
        interval: config.interval,
        timer: null,
        isPaused: false
    };
    
    const carouselData = window.carousels[carouselId];
    
    // Auto-play functionality
    function startAutoPlay() {
        if (!carouselData.autoPlay || carouselData.totalSlides <= 1) return;
        
        stopAutoPlay(); // Clear any existing timer
        carouselData.timer = setInterval(() => {
            if (!carouselData.isPaused) {
                carouselNext(carouselId);
            }
        }, carouselData.interval);
    }
    
    function stopAutoPlay() {
        if (carouselData.timer) {
            clearInterval(carouselData.timer);
            carouselData.timer = null;
        }
    }
    
    // Pause on hover
    if (config.pauseOnHover) {
        carousel.addEventListener('mouseenter', () => {
            carouselData.isPaused = true;
        });
        
        carousel.addEventListener('mouseleave', () => {
            carouselData.isPaused = false;
        });
    }
    
    // Keyboard navigation
    carousel.addEventListener('keydown', (e) => {
        switch(e.key) {
            case 'ArrowLeft':
                e.preventDefault();
                carouselPrevious(carouselId);
                break;
            case 'ArrowRight':
                e.preventDefault();
                carouselNext(carouselId);
                break;
        }
    });
    
    // Make carousel focusable for keyboard navigation
    carousel.setAttribute('tabindex', '0');
    
    // Start auto-play
    startAutoPlay();
    
    // Store control functions
    carouselData.startAutoPlay = startAutoPlay;
    carouselData.stopAutoPlay = stopAutoPlay;
}

/**
 * Go to specific slide
 * @param {string} carouselId - Carousel ID
 * @param {number} index - Target slide index
 */
function carouselGoTo(carouselId, index) {
    const carouselData = window.carousels[carouselId];
    if (!carouselData) return;
    
    const carousel = document.getElementById(carouselId);
    const slides = carousel.querySelectorAll('.carousel-slide');
    const dots = carousel.querySelectorAll('.carousel-dot');
    
    // Remove active class from current slide and dot
    slides[carouselData.currentIndex].classList.remove('active');
    if (dots[carouselData.currentIndex]) {
        dots[carouselData.currentIndex].classList.remove('active');
    }
    
    // Update index
    carouselData.currentIndex = index;
    
    // Add active class to new slide and dot
    slides[carouselData.currentIndex].classList.add('active');
    if (dots[carouselData.currentIndex]) {
        dots[carouselData.currentIndex].classList.add('active');
    }
    
    // Restart auto-play
    if (carouselData.autoPlay) {
        carouselData.startAutoPlay();
    }
}

/**
 * Go to next slide
 * @param {string} carouselId - Carousel ID
 */
function carouselNext(carouselId) {
    const carouselData = window.carousels[carouselId];
    if (!carouselData) return;
    
    const nextIndex = carouselData.currentIndex === carouselData.totalSlides - 1 
        ? 0 
        : carouselData.currentIndex + 1;
    
    carouselGoTo(carouselId, nextIndex);
}

/**
 * Go to previous slide
 * @param {string} carouselId - Carousel ID
 */
function carouselPrevious(carouselId) {
    const carouselData = window.carousels[carouselId];
    if (!carouselData) return;
    
    const prevIndex = carouselData.currentIndex === 0 
        ? carouselData.totalSlides - 1 
        : carouselData.currentIndex - 1;
    
    carouselGoTo(carouselId, prevIndex);
}

/**
 * Stop carousel auto-play
 * @param {string} carouselId - Carousel ID
 */
function carouselStop(carouselId) {
    const carouselData = window.carousels[carouselId];
    if (!carouselData) return;
    
    carouselData.autoPlay = false;
    carouselData.stopAutoPlay();
}

/**
 * Start carousel auto-play
 * @param {string} carouselId - Carousel ID
 */
function carouselStart(carouselId) {
    const carouselData = window.carousels[carouselId];
    if (!carouselData) return;
    
    carouselData.autoPlay = true;
    carouselData.startAutoPlay();
}

/**
 * Article Card Click Handler
 * @param {Object} article - Article data
 * @param {HTMLElement} cardElement - Card DOM element
 */
function handleArticleCardClick(article, cardElement) {
    // Default behavior - can be overridden
    console.log('Article clicked:', article);
    
    // Example: Navigate to article page
    if (article.slug) {
        // window.location.href = `/article/${article.slug}`;
    } else if (article.id) {
        // window.location.href = `/article/${article.id}`;
    }
    
    // Add click animation
    if (cardElement) {
        cardElement.style.transform = 'scale(0.98)';
        setTimeout(() => {
            cardElement.style.transform = '';
        }, 150);
    }
}

/**
 * Create article card programmatically
 * @param {Object} article - Article data
 * @param {Object} options - Card options
 * @returns {HTMLElement} - Article card element
 */
function createArticleCard(article, options = {}) {
    const defaults = {
        layout: 'vertical',
        size: 'medium',
        showCategory: true,
        showAuthor: true,
        showReadingTime: true,
        showExcerpt: true,
        showDate: true,
        onClick: null
    };
    
    const config = Object.assign({}, defaults, options);
    
    // Create card element
    const card = document.createElement('article');
    card.className = `article-card ${config.layout === 'horizontal' ? 'horizontal' : ''}`;
    
    // Category colors
    const categoryColors = {
        fashion: 'category-fashion',
        technology: 'category-technology',
        travel: 'category-travel',
        food: 'category-food',
        luxury: 'category-luxury',
        people: 'category-people',
        lifestyle: 'category-lifestyle'
    };
    
    const categoryClass = categoryColors[article.category?.toLowerCase()] || 'category-default';
    
    // Format date
    let formattedDate = '';
    if (article.published_at || article.date) {
        const date = new Date(article.published_at || article.date);
        formattedDate = date.toLocaleDateString('en-US', {
            month: 'short',
            day: 'numeric',
            year: 'numeric'
        });
    }
    
    // Build HTML
    card.innerHTML = `
        <div class="article-image-container">
            ${article.hero_image || article.image ? 
                `<img src="${article.hero_image || article.image}" 
                     alt="${article.title}" 
                     class="article-image" 
                     loading="lazy">` :
                `<div class="article-placeholder">
                    <svg width="48" height="48" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/>
                    </svg>
                </div>`
            }
            ${config.showCategory && article.category ? 
                `<div class="category-badge ${categoryClass}">
                    ${article.category.toUpperCase()}
                </div>` : ''
            }
        </div>
        <div class="article-content">
            <h3 class="article-title">${article.title}</h3>
            ${config.showExcerpt && (article.dek || article.excerpt) ? 
                `<p class="article-excerpt">${article.dek || article.excerpt}</p>` : ''
            }
            <div class="article-meta">
                <div class="article-meta-left">
                    ${config.showAuthor && (article.author_name || article.author) ? 
                        `<span class="article-author">${article.author_name || article.author}</span>` : ''
                    }
                    ${config.showReadingTime && article.reading_time ? 
                        `<span class="reading-time">⏱ ${article.reading_time} min read</span>` : ''
                    }
                </div>
                ${config.showDate && formattedDate ? 
                    `<span class="article-date">${formattedDate}</span>` : ''
                }
            </div>
        </div>
    `;
    
    // Add click handler
    card.addEventListener('click', () => {
        if (config.onClick) {
            config.onClick(article, card);
        } else {
            handleArticleCardClick(article, card);
        }
    });
    
    // Add keyboard support
    card.setAttribute('tabindex', '0');
    card.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            card.click();
        }
    });
    
    return card;
}

/**
 * Render multiple article cards
 * @param {Array} articles - Array of article objects
 * @param {HTMLElement} container - Container element
 * @param {Object} options - Card options
 */
function renderArticleCards(articles, container, options = {}) {
    if (!container || !Array.isArray(articles)) return;
    
    // Clear container
    container.innerHTML = '';
    
    // Create and append cards
    articles.forEach(article => {
        const card = createArticleCard(article, options);
        container.appendChild(card);
    });
}

/**
 * Initialize all components on page load
 */
function initializeComponents() {
    // Initialize all carousels
    document.querySelectorAll('.image-carousel').forEach(carousel => {
        const carouselId = carousel.id;
        if (carouselId && !window.carousels[carouselId]) {
            initializeCarousel(carouselId);
        }
    });
    
    // Add intersection observer for lazy loading
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src || img.src;
                    img.classList.remove('lazy');
                    observer.unobserve(img);
                }
            });
        });
        
        document.querySelectorAll('img[data-src]').forEach(img => {
            imageObserver.observe(img);
        });
    }
}

// Auto-initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initializeComponents);
} else {
    initializeComponents();
}

// Export functions for module usage
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        initializeCarousel,
        carouselGoTo,
        carouselNext,
        carouselPrevious,
        carouselStop,
        carouselStart,
        createArticleCard,
        renderArticleCards,
        handleArticleCardClick,
        initializeComponents
    };
}