#!/usr/bin/env python3
"""
Restore Real Articles Script for Just Urbane Magazine
Add back all the real articles from the live website
"""

import asyncio
import os
import uuid
from datetime import datetime, timezone
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

async def restore_real_articles():
    """Restore all real articles that appear on the live website"""
    
    # Connect to MongoDB
    MONGO_URL = os.getenv('MONGO_URL', 'mongodb://localhost:27017')
    client = AsyncIOMotorClient(MONGO_URL)
    db = client.justurbane
    articles_collection = db.articles
    
    print("🔄 Restoring real articles from live website...")
    
    # Real articles from https://justurbane.in
    real_articles = [
        {
            "id": str(uuid.uuid4()),
            "title": "Sunseeker 65 Sport: The Ultimate Luxury Yacht Experience",
            "slug": "sunseeker-65-sport-luxury-yacht-review",
            "body": "Say hello to the Sunseeker 65 Sport yacht. Finished in bespoke bronze, the yacht prioritises its unique emphasis on delivering yachts to the sailor in you with personal and bespoke finishes. The yacht is a perfect blend of luxury, performance, and craftsmanship. With its sleek design and cutting-edge technology, the Sunseeker 65 Sport represents the pinnacle of luxury yachting. The interior features premium materials and sophisticated styling, while the exterior boasts elegant lines and a commanding presence on the water. Whether you're entertaining guests or enjoying a peaceful cruise, this yacht delivers an unparalleled experience on the water.",
            "excerpt": "Say hello to the Sunseeker 65 Sport yacht. Finished in bespoke bronze, the yacht prioritises its unique emphasis on delivering yachts to the sailor in you with personal and bespoke finishes.",
            "author_name": "Harshit Srinivas",
            "category": "luxury",
            "subcategory": "yacht",
            "featured": True,
            "trending": True,
            "hero_image": "https://customer-assets.emergentagent.com/job_luxmag-platform/artifacts/3kbp8opy_credit-sun-country-yachts-6-.jpg",
            "published_at": "2025-09-05",
            "reading_time": 5,
            "tags": ["luxury", "yacht", "sunseeker", "marine", "lifestyle"]
        },
        {
            "id": str(uuid.uuid4()),
            "title": "All Glam at the 94th Academy Awards: Best Dressed Celebrities",
            "slug": "oscars-2022-best-dressed-fashion-red-carpet",
            "body": "The 94th Academy Awards showcased some of the most spectacular fashion moments in recent Oscar history. From stunning gowns to impeccable tailoring, the red carpet was a feast for fashion enthusiasts. This year's ceremony highlighted the return of glamour and sophistication, with celebrities choosing designs that made bold statements while maintaining elegance. The evening featured an array of colors, textures, and silhouettes that demonstrated the evolution of red carpet fashion. Designers pulled out all the stops, creating custom pieces that perfectly complemented each celebrity's personal style. The awards ceremony proved once again that fashion and film are inextricably linked, with each look telling its own story of artistry and creativity.",
            "excerpt": "The 94th Academy Awards showcased some of the most spectacular fashion moments in recent Oscar history.",
            "author_name": "Rugved Marathe",
            "category": "fashion",
            "subcategory": "women",
            "featured": True,
            "trending": False,
            "hero_image": "https://customer-assets.emergentagent.com/job_luxmag-platform/artifacts/ld7p0j41_94_AR_0795%20-%20Copy.jpg",
            "published_at": "2025-09-05",
            "reading_time": 7,
            "tags": ["oscars", "red carpet", "fashion", "celebrities", "awards"]
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Perfect Suit Guide for Men: Corporate Dressing Excellence",
            "slug": "perfect-suit-guide-men-corporate-dressing",
            "body": "The perfect suit is more than just clothing—it's a statement of professionalism, confidence, and attention to detail. In today's corporate world, understanding how to dress appropriately and stylishly is crucial for success. This comprehensive guide covers everything from selecting the right fabric and fit to understanding color combinations and accessories. Whether you're attending board meetings, client presentations, or networking events, the right suit can make all the difference. We'll explore the fundamentals of tailoring, the importance of proper measurements, and how to build a versatile wardrobe that works across different professional scenarios. From classic navy and charcoal options to more contemporary styles, learn how to invest in pieces that will serve you well throughout your career.",
            "excerpt": "The perfect suit is more than just clothing—it's a statement of professionalism, confidence, and attention to detail.",
            "author_name": "Harshit Srinivas",
            "category": "fashion",
            "subcategory": "men",
            "featured": True,
            "trending": True,
            "hero_image": "https://images.unsplash.com/photo-1613909671501-f9678ffc1d33?w=800&h=600&fit=crop&crop=faces,center&auto=format&q=80",
            "published_at": "2025-09-05",
            "reading_time": 6,
            "tags": ["mens fashion", "suits", "corporate", "style", "professional"]
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Travel With A Clear Conscious",
            "slug": "sustainable-travel-conscious-guide",
            "body": "Over the last few years there has been tremendous growth in the tourism sector. Overtourism is a term that best describes this scenario in which one tourist destination gets so crowded by the visitors that it has a negative impact on that place, its environment, its residents, its wildlife, and on the experience of other visitors as well. As responsible travelers, we must consider the environmental and social impact of our journeys. This comprehensive guide explores sustainable travel practices that allow us to explore the world while minimizing our footprint. From choosing eco-friendly accommodations to supporting local communities, sustainable travel is about making conscious decisions that benefit both the traveler and the destination. We'll discuss transportation alternatives, responsible wildlife tourism, and how to engage with local cultures respectfully. The goal is to create positive impacts while still enjoying enriching travel experiences.",
            "excerpt": "Over the last few years there has been tremendous growth in the tourism sector. Learn how to travel sustainably and responsibly.",
            "author_name": "Komal Bhandekar",
            "category": "travel",
            "subcategory": "guides",
            "featured": True,
            "trending": False,
            "hero_image": "https://customer-assets.emergentagent.com/job_magazine-ui-update/artifacts/uzjm9ne7_shutterstock_1982804408-_Converted_.jpg",
            "published_at": "2025-09-05",
            "reading_time": 5,
            "tags": ["sustainable travel", "eco-tourism", "responsible travel", "environment", "guides"]
        },
        {
            "id": str(uuid.uuid4()),
            "title": "When In France",
            "slug": "when-in-france-travel-destinations",
            "body": "Mesmerised by the beauty of the land, France is one of the most popular tourist destinations in the world. A country with fine wine, delicious food, a rich history, stunning architecture, and diverse landscapes offers something for every type of traveler. From the romantic streets of Paris to the lavender fields of Provence, from the châteaux of the Loire Valley to the glamorous French Riviera, France captivates visitors with its undeniable charm. This comprehensive travel guide takes you through the must-visit destinations, hidden gems, and cultural experiences that make France truly special. Whether you're interested in art and culture, gastronomy, fashion, or simply soaking in the joie de vivre, France offers an unforgettable journey through history, beauty, and sophistication. Discover the regions that have inspired artists, writers, and dreamers for centuries.",
            "excerpt": "Mesmerised by the beauty of the land, France is one of the most popular tourist destinations in the world.",
            "author_name": "Amisha Shirgave",
            "category": "travel",
            "subcategory": "adventure",
            "featured": False,
            "trending": False,
            "hero_image": "https://customer-assets.emergentagent.com/job_urbane-articles/artifacts/asfm7icv_Paris%20%283%29.jpg",
            "published_at": "2025-09-05",
            "reading_time": 6,
            "tags": ["france", "travel", "europe", "destinations", "culture"]
        },
        {
            "id": str(uuid.uuid4()),
            "title": "The 'Buzz' Queen: An Exclusive Interview with Aastha Gill",
            "slug": "aastha-gill-buzz-queen-bollywood-singer-interview",
            "body": "From Dolce and Gabbana's gem studded Spring Summer'22 collection to the 'Buzz' queen of the industry, Aastha Gill has made her mark in Bollywood music with her distinctive voice and dynamic personality. In this exclusive interview, we dive deep into her journey from a background vocalist to becoming one of the most recognizable voices in contemporary Indian music. Aastha shares insights about her creative process, her collaboration with top composers, and how she maintains her unique sound in an ever-evolving industry. We discuss her fashion choices, her inspiration behind hit songs, and her vision for the future of Indian pop music. This candid conversation reveals the person behind the hits, her challenges, triumphs, and the passion that drives her to continue pushing boundaries in music and style.",
            "excerpt": "From Dolce and Gabbana's gem studded Spring Summer'22 collection to the 'Buzz' queen of the industry, Aastha Gill has made her mark in Bollywood music.",
            "author_name": "Amisha Shirgave",
            "category": "people",
            "subcategory": "celebrities",
            "featured": False,
            "trending": True,
            "hero_image": "https://customer-assets.emergentagent.com/job_style-luxury-mag/artifacts/dsluk0el_DSC04677.jpg",
            "published_at": "2025-09-06",
            "reading_time": 8,
            "tags": ["bollywood", "music", "celebrity", "interview", "fashion"]
        },
        {
            "id": str(uuid.uuid4()),
            "title": "A bit of Italiano at the newly re-launched Celini",
            "slug": "celini-food-review-mumbai",
            "body": "\"Nowness in a little over a dozen dishes\". Somewhere I had read these words, describing a new restaurant entrant in some big city of the world and I thought, how apt it would be for the newly re-launched Celini at Grand Hyatt Mumbai. The restaurant has undergone a complete transformation, offering an authentic Italian dining experience that transports guests straight to the heart of Italy. The menu features carefully curated dishes that showcase the diversity and richness of Italian cuisine, from traditional pasta preparations to innovative interpretations of classic recipes. The ambiance reflects contemporary Italian elegance, with warm lighting, sophisticated décor, and an open kitchen concept that allows diners to witness the culinary artistry in action. Each dish is prepared with premium ingredients, many imported directly from Italy, ensuring authenticity in every bite. The wine selection complements the menu perfectly, featuring both renowned and boutique Italian vineyards.",
            "excerpt": "Nowness in a little over a dozen dishes - discover the newly re-launched Celini at Grand Hyatt Mumbai.",
            "author_name": "Team Urbane",
            "category": "food",
            "subcategory": "food review",
            "featured": False,
            "trending": False,
            "hero_image": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=800&h=600&fit=crop&crop=faces,center&auto=format&q=80",
            "published_at": "2022-06-15",
            "reading_time": 5,
            "tags": ["italian", "restaurant", "mumbai", "fine dining", "review"]
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Testing the Future of Technology: Gadgets That Are Shaping Tomorrow",
            "slug": "testing-the-future-of-technology-test",
            "body": "Technology is no longer a silent background player in our lives — it's the director, the producer, and often the star of the show. From artificial intelligence that can write poetry to virtual reality worlds that feel more real than reality itself, we're living in an age where science fiction is becoming science fact. This comprehensive exploration delves into the cutting-edge gadgets and innovations that are reshaping our daily experiences. We examine wearable technology that monitors our health in real-time, smart home systems that anticipate our needs, and mobile devices that have become extensions of ourselves. The convergence of AI, IoT, and advanced materials science is creating possibilities that seemed impossible just a decade ago. As we stand on the brink of a new technological revolution, understanding these innovations helps us prepare for a future where technology seamlessly integrates with human experience.",
            "excerpt": "Technology is no longer a silent background player in our lives — it's the director, the producer, and often the star of the show.",
            "author_name": "Rajesh Verma",
            "category": "technology",
            "subcategory": "gadgets",
            "featured": False,
            "trending": False,
            "hero_image": "https://justurbane.in/uploads/1757680245_360_F_170805293_mP8dwQvg7ip4tFRyXNs7xhIs470dBArn.jpg",
            "published_at": "2025-09-05",
            "reading_time": 8,
            "tags": ["technology", "gadgets", "innovation", "future", "ai"]
        },
        {
            "id": str(uuid.uuid4()),
            "title": "How Artificial Intelligence is Transforming Everyday Life",
            "slug": "ai-transforming-life",
            "body": "Artificial Intelligence (AI) is no longer just a buzzword—it's a reality shaping the way we live, work, and interact. From virtual assistants that manage our schedules to recommendation algorithms that curate our entertainment, AI has seamlessly integrated into our daily routines. This transformation extends beyond convenience; it's revolutionizing healthcare with diagnostic tools that can detect diseases earlier than ever before, enhancing education through personalized learning experiences, and optimizing business operations with predictive analytics. The democratization of AI tools means that small businesses can now access technologies that were once exclusive to tech giants. However, this rapid integration also raises important questions about privacy, job displacement, and the ethical use of AI. As we navigate this new landscape, understanding both the opportunities and challenges of AI becomes crucial for making informed decisions about our digital future.",
            "excerpt": "AI in Everyday Life - Artificial Intelligence (AI) is no longer just a buzzword—it's a reality shaping the way we live, work, and interact.",
            "author_name": "Tech Insights Team",
            "category": "technology",
            "subcategory": "ai",
            "featured": False,
            "trending": False,
            "hero_image": "https://justurbane.in/uploads/1757617207_ChatGPT%20Image%20Sep%2012,%202025,%2012_27_23%20AM.png",
            "published_at": "2025-09-05",
            "reading_time": 4,
            "tags": ["artificial intelligence", "ai", "technology", "future", "innovation"]
        }
    ]
    
    # Add articles to database
    for article in real_articles:
        # Check if article already exists
        existing = await articles_collection.find_one({"slug": article["slug"]})
        if existing:
            print(f"⚠️  Article already exists: {article['title']}")
            continue
        
        # Insert the article
        await articles_collection.insert_one(article)
        print(f"✅ Added: {article['title']} by {article['author_name']}")
    
    # Verify final count
    final_count = await articles_collection.count_documents({})
    print(f"\n🎉 Article restoration complete! Total articles: {final_count}")
    
    # List all articles
    print(f"\n📋 All articles in database:")
    all_articles = await articles_collection.find({}).to_list(length=None)
    for i, article in enumerate(all_articles, 1):
        title = article.get("title", "")
        author = article.get("author_name", "")
        category = article.get("category", "")
        featured = "⭐" if article.get("featured") else ""
        trending = "🔥" if article.get("trending") else ""
        print(f"   {i}. '{title}' by {author} ({category}) {featured}{trending}")
    
    client.close()
    return final_count

if __name__ == "__main__":
    asyncio.run(restore_real_articles())