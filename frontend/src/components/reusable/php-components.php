<?php
/**
 * PHP-Compatible Reusable Components
 * These components can be easily integrated into PHP projects
 */

class ReusableComponents {
    
    /**
     * Generate Image Carousel HTML
     * @param array $images Array of image data with 'url', 'title', 'subtitle'
     * @param string $id Unique ID for the carousel
     * @param array $options Configuration options
     * @return string HTML markup for carousel
     */
    public static function imageCarousel($images = [], $id = 'carousel', $options = []) {
        // Default options
        $defaults = [
            'height' => '400px',
            'autoPlay' => true,
            'showDots' => true,
            'showArrows' => true,
            'interval' => 5000
        ];
        
        $options = array_merge($defaults, $options);
        
        // Default images if none provided
        if (empty($images)) {
            $images = [
                [
                    'url' => 'https://images.unsplash.com/photo-1560472354-b33ff0c44a43?w=1200&h=600&fit=crop',
                    'title' => 'Luxury Living',
                    'subtitle' => 'Experience the finest in modern luxury lifestyle'
                ],
                [
                    'url' => 'https://images.unsplash.com/photo-1544551763-46a013bb70d5?w=1200&h=600&fit=crop',
                    'title' => 'Premium Yachts',
                    'subtitle' => 'Discover the ultimate luxury yacht experience'
                ],
                [
                    'url' => 'https://images.unsplash.com/photo-1469334031218-e382a71b716b?w=1200&h=600&fit=crop',
                    'title' => 'Fashion Forward',
                    'subtitle' => 'Stay ahead with the latest fashion trends'
                ]
            ];
        }
        
        ob_start();
        ?>
        <div class="image-carousel" id="<?php echo htmlspecialchars($id); ?>" style="height: <?php echo htmlspecialchars($options['height']); ?>">
            <div class="carousel-container">
                <?php foreach ($images as $index => $image): ?>
                <div class="carousel-slide <?php echo $index === 0 ? 'active' : ''; ?>" 
                     style="background-image: url('<?php echo htmlspecialchars($image['url']); ?>')">
                    <div class="carousel-overlay">
                        <div class="carousel-content">
                            <?php if (!empty($image['title'])): ?>
                            <h2 class="carousel-title"><?php echo htmlspecialchars($image['title']); ?></h2>
                            <?php endif; ?>
                            <?php if (!empty($image['subtitle'])): ?>
                            <p class="carousel-subtitle"><?php echo htmlspecialchars($image['subtitle']); ?></p>
                            <?php endif; ?>
                        </div>
                    </div>
                </div>
                <?php endforeach; ?>
            </div>
            
            <?php if ($options['showArrows'] && count($images) > 1): ?>
            <button class="carousel-nav carousel-prev" onclick="carouselPrevious('<?php echo $id; ?>')">&#8249;</button>
            <button class="carousel-nav carousel-next" onclick="carouselNext('<?php echo $id; ?>')">&#8250;</button>
            <?php endif; ?>
            
            <?php if ($options['showDots'] && count($images) > 1): ?>
            <div class="carousel-dots">
                <?php foreach ($images as $index => $image): ?>
                <div class="carousel-dot <?php echo $index === 0 ? 'active' : ''; ?>" 
                     onclick="carouselGoTo('<?php echo $id; ?>', <?php echo $index; ?>)"></div>
                <?php endforeach; ?>
            </div>
            <?php endif; ?>
        </div>
        
        <script>
        // Initialize carousel for <?php echo $id; ?>
        if (!window.carousels) window.carousels = {};
        window.carousels['<?php echo $id; ?>'] = {
            currentIndex: 0,
            totalSlides: <?php echo count($images); ?>,
            autoPlay: <?php echo $options['autoPlay'] ? 'true' : 'false'; ?>,
            interval: <?php echo $options['interval']; ?>,
            timer: null
        };
        
        <?php if ($options['autoPlay']): ?>
        // Start auto-play
        window.carousels['<?php echo $id; ?>'].timer = setInterval(function() {
            carouselNext('<?php echo $id; ?>');
        }, <?php echo $options['interval']; ?>);
        <?php endif; ?>
        </script>
        <?php
        return ob_get_clean();
    }
    
    /**
     * Generate Article Card HTML
     * @param array $article Article data
     * @param string $layout 'vertical' or 'horizontal'
     * @param string $size 'small', 'medium', 'large'
     * @param array $options Additional options
     * @return string HTML markup for article card
     */
    public static function articleCard($article, $layout = 'vertical', $size = 'medium', $options = []) {
        // Default options
        $defaults = [
            'showCategory' => true,
            'showAuthor' => true,
            'showReadingTime' => true,
            'showExcerpt' => true,
            'showDate' => true,
            'onClick' => null
        ];
        
        $options = array_merge($defaults, $options);
        
        // Size configurations
        $sizeClasses = [
            'small' => [
                'container' => 'max-w-sm',
                'image' => 'h-48',
                'title' => 'text-lg',
                'padding' => 'p-4'
            ],
            'medium' => [
                'container' => 'max-w-md',
                'image' => 'h-56',
                'title' => 'text-xl',
                'padding' => 'p-5'
            ],
            'large' => [
                'container' => 'max-w-lg',
                'image' => 'h-64',
                'title' => 'text-2xl',
                'padding' => 'p-6'
            ]
        ];
        
        $sizeConfig = $sizeClasses[$size] ?? $sizeClasses['medium'];
        
        // Category colors
        $categoryColors = [
            'fashion' => 'category-fashion',
            'technology' => 'category-technology',
            'travel' => 'category-travel',
            'food' => 'category-food',
            'luxury' => 'category-luxury',
            'people' => 'category-people',
            'lifestyle' => 'category-lifestyle'
        ];
        
        $categoryClass = $categoryColors[strtolower($article['category'] ?? '')] ?? 'category-default';
        
        // Format date
        $formattedDate = '';
        if (!empty($article['published_at']) || !empty($article['date'])) {
            $date = $article['published_at'] ?? $article['date'];
            $formattedDate = date('M j, Y', strtotime($date));
        }
        
        ob_start();
        ?>
        <article class="article-card <?php echo $layout === 'horizontal' ? 'horizontal' : ''; ?>"
                 <?php if ($options['onClick']): ?>
                 onclick="<?php echo htmlspecialchars($options['onClick']); ?>"
                 style="cursor: pointer;"
                 <?php endif; ?>>
            
            <!-- Image Container -->
            <div class="article-image-container">
                <?php if (!empty($article['hero_image']) || !empty($article['image'])): ?>
                <img src="<?php echo htmlspecialchars($article['hero_image'] ?? $article['image']); ?>" 
                     alt="<?php echo htmlspecialchars($article['title']); ?>" 
                     class="article-image">
                <?php else: ?>
                <div class="article-placeholder">
                    <svg width="48" height="48" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/>
                    </svg>
                </div>
                <?php endif; ?>
                
                <?php if ($options['showCategory'] && !empty($article['category'])): ?>
                <div class="category-badge <?php echo $categoryClass; ?>">
                    <?php echo htmlspecialchars(strtoupper($article['category'])); ?>
                </div>
                <?php endif; ?>
            </div>
            
            <!-- Content Container -->
            <div class="article-content">
                <h3 class="article-title">
                    <?php echo htmlspecialchars($article['title']); ?>
                </h3>
                
                <?php if ($options['showExcerpt'] && !empty($article['dek'] ?? $article['excerpt'])): ?>
                <p class="article-excerpt">
                    <?php echo htmlspecialchars($article['dek'] ?? $article['excerpt']); ?>
                </p>
                <?php endif; ?>
                
                <!-- Meta Information -->
                <div class="article-meta">
                    <div class="article-meta-left">
                        <?php if ($options['showAuthor'] && !empty($article['author_name'] ?? $article['author'])): ?>
                        <span class="article-author">
                            <?php echo htmlspecialchars($article['author_name'] ?? $article['author']); ?>
                        </span>
                        <?php endif; ?>
                        
                        <?php if ($options['showReadingTime'] && !empty($article['reading_time'])): ?>
                        <span class="reading-time">
                            ⏱ <?php echo (int)$article['reading_time']; ?> min read
                        </span>
                        <?php endif; ?>
                    </div>
                    
                    <?php if ($options['showDate'] && $formattedDate): ?>
                    <span class="article-date"><?php echo $formattedDate; ?></span>
                    <?php endif; ?>
                </div>
            </div>
        </article>
        <?php
        return ob_get_clean();
    }
    
    /**
     * Generate CSS for components
     * @return string CSS styles
     */
    public static function getCSS() {
        return file_get_contents(__DIR__ . '/component-styles.css');
    }
    
    /**
     * Generate JavaScript for components
     * @return string JavaScript code
     */
    public static function getJavaScript() {
        return file_get_contents(__DIR__ . '/component-scripts.js');
    }
}

// Example usage:
/*
// Sample data
$carouselImages = [
    [
        'url' => 'image1.jpg',
        'title' => 'Title 1',
        'subtitle' => 'Subtitle 1'
    ],
    [
        'url' => 'image2.jpg',
        'title' => 'Title 2',
        'subtitle' => 'Subtitle 2'
    ]
];

$sampleArticle = [
    'title' => 'Sample Article Title',
    'dek' => 'This is a sample article excerpt that describes the content.',
    'hero_image' => 'sample-image.jpg',
    'category' => 'technology',
    'author_name' => 'John Doe',
    'reading_time' => 5,
    'published_at' => '2025-01-01'
];

// Generate components
echo ReusableComponents::imageCarousel($carouselImages);
echo ReusableComponents::articleCard($sampleArticle, 'vertical', 'medium');
*/
?>