#!/usr/bin/env python3
"""
Article Database Analysis for Just Urbane Magazine
Comprehensive analysis to identify real vs test/dummy articles in the database
"""

import requests
import json
import time
from datetime import datetime
from typing import Dict, Any, List, Optional

class ArticleDatabaseAnalyzer:
    def __init__(self, base_url: str = "https://just-urbane-sync.preview.emergentagent.com/api"):
        self.base_url = base_url
        self.session = requests.Session()
        self.analysis_results = []
        
    def log_analysis(self, analysis_name: str, message: str, data: Any = None):
        """Log analysis results"""
        result = {
            "analysis": analysis_name,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "data": data
        }
        self.analysis_results.append(result)
        print(f"📊 {analysis_name}: {message}")
        
    def get_all_articles(self) -> List[Dict]:
        """Get all articles from the database"""
        try:
            response = self.session.get(f"{self.base_url}/articles?limit=100", timeout=15)
            if response.status_code == 200:
                articles = response.json()
                if isinstance(articles, list):
                    self.log_analysis("Database Connection", f"Successfully retrieved {len(articles)} articles from database")
                    return articles
                else:
                    self.log_analysis("Database Connection", f"Invalid response format: {type(articles)}")
                    return []
            else:
                self.log_analysis("Database Connection", f"Failed to retrieve articles: HTTP {response.status_code}")
                return []
        except Exception as e:
            self.log_analysis("Database Connection", f"Error retrieving articles: {str(e)}")
            return []
    
    def analyze_article_titles_and_content(self, articles: List[Dict]) -> Dict:
        """Analyze article titles and content to identify real vs test articles"""
        
        # Keywords that indicate test/dummy articles
        test_indicators = [
            "test", "dummy", "sample", "example", "lorem ipsum", "placeholder",
            "jwt test", "api test", "testing", "temp", "temporary", "draft"
        ]
        
        # Keywords that indicate real premium content
        real_content_indicators = [
            "fashion", "luxury", "style", "business", "technology", "travel",
            "health", "culture", "art", "entertainment", "guide", "review",
            "premium", "exclusive", "professional", "expert"
        ]
        
        real_articles = []
        test_articles = []
        suspicious_articles = []
        
        for article in articles:
            title = article.get("title", "").lower()
            body = article.get("body", "").lower()
            author = article.get("author_name", "").lower()
            category = article.get("category", "").lower()
            
            # Check for test indicators
            is_test = any(indicator in title or indicator in body or indicator in author 
                         for indicator in test_indicators)
            
            # Check for real content indicators
            has_real_content = any(indicator in title or indicator in body or indicator in category 
                                 for indicator in real_content_indicators)
            
            # Content length analysis
            content_length = len(article.get("body", ""))
            title_length = len(article.get("title", ""))
            
            # Classification logic
            if is_test:
                test_articles.append({
                    "id": article.get("id"),
                    "title": article.get("title"),
                    "author": article.get("author_name"),
                    "category": article.get("category"),
                    "content_length": content_length,
                    "reason": "Contains test indicators"
                })
            elif has_real_content and content_length > 200 and title_length > 10:
                real_articles.append({
                    "id": article.get("id"),
                    "title": article.get("title"),
                    "author": article.get("author_name"),
                    "category": article.get("category"),
                    "content_length": content_length,
                    "published_at": article.get("published_at"),
                    "slug": article.get("slug")
                })
            else:
                suspicious_articles.append({
                    "id": article.get("id"),
                    "title": article.get("title"),
                    "author": article.get("author_name"),
                    "category": article.get("category"),
                    "content_length": content_length,
                    "reason": f"Short content ({content_length} chars) or unclear classification"
                })
        
        return {
            "real_articles": real_articles,
            "test_articles": test_articles,
            "suspicious_articles": suspicious_articles
        }
    
    def analyze_by_category_distribution(self, articles: List[Dict]) -> Dict:
        """Analyze articles by category to identify patterns"""
        category_distribution = {}
        
        for article in articles:
            category = article.get("category", "unknown")
            if category not in category_distribution:
                category_distribution[category] = []
            
            category_distribution[category].append({
                "id": article.get("id"),
                "title": article.get("title"),
                "author": article.get("author_name"),
                "content_length": len(article.get("body", "")),
                "published_at": article.get("published_at")
            })
        
        return category_distribution
    
    def analyze_by_author_patterns(self, articles: List[Dict]) -> Dict:
        """Analyze articles by author to identify patterns"""
        author_distribution = {}
        
        for article in articles:
            author = article.get("author_name", "unknown")
            if author not in author_distribution:
                author_distribution[author] = []
            
            author_distribution[author].append({
                "id": article.get("id"),
                "title": article.get("title"),
                "category": article.get("category"),
                "content_length": len(article.get("body", "")),
                "published_at": article.get("published_at")
            })
        
        return author_distribution
    
    def analyze_content_quality(self, articles: List[Dict]) -> Dict:
        """Analyze content quality to identify professional vs test content"""
        high_quality = []
        medium_quality = []
        low_quality = []
        
        for article in articles:
            title = article.get("title", "")
            body = article.get("body", "")
            author = article.get("author_name", "")
            
            # Quality indicators
            content_length = len(body)
            has_proper_title = len(title) > 20 and not title.lower().startswith("test")
            has_author = len(author) > 3 and not author.lower().startswith("test")
            has_substantial_content = content_length > 500
            has_professional_language = any(word in body.lower() for word in [
                "professional", "luxury", "premium", "exclusive", "sophisticated",
                "elegant", "contemporary", "innovative", "exceptional"
            ])
            
            quality_score = sum([
                has_proper_title,
                has_author,
                has_substantial_content,
                has_professional_language
            ])
            
            article_info = {
                "id": article.get("id"),
                "title": title,
                "author": author,
                "category": article.get("category"),
                "content_length": content_length,
                "quality_score": quality_score,
                "published_at": article.get("published_at")
            }
            
            if quality_score >= 3:
                high_quality.append(article_info)
            elif quality_score >= 2:
                medium_quality.append(article_info)
            else:
                low_quality.append(article_info)
        
        return {
            "high_quality": high_quality,
            "medium_quality": medium_quality,
            "low_quality": low_quality
        }
    
    def identify_live_website_articles(self, articles: List[Dict]) -> List[Dict]:
        """Identify articles that likely appear on the live website"""
        
        # Articles that are likely to be on live website based on:
        # 1. Professional titles
        # 2. Substantial content
        # 3. Real author names
        # 4. Proper categories
        # 5. Not test content
        
        live_website_candidates = []
        
        professional_titles = [
            "perfect suit guide", "sustainable travel", "when in france", "men's fashion",
            "luxury", "premium", "guide", "review", "style", "business", "technology"
        ]
        
        for article in articles:
            title = article.get("title", "").lower()
            body = article.get("body", "")
            author = article.get("author_name", "")
            category = article.get("category", "")
            
            # Check if title contains professional keywords
            has_professional_title = any(keyword in title for keyword in professional_titles)
            
            # Check content quality
            has_substantial_content = len(body) > 300
            has_real_author = len(author) > 3 and not any(test_word in author.lower() 
                                                        for test_word in ["test", "dummy", "sample"])
            has_valid_category = category in ["fashion", "travel", "business", "technology", 
                                            "health", "culture", "art", "entertainment"]
            
            # Not a test article
            is_not_test = not any(test_word in title for test_word in ["test", "jwt", "api", "dummy"])
            
            if (has_professional_title or (has_substantial_content and has_real_author)) and has_valid_category and is_not_test:
                live_website_candidates.append({
                    "id": article.get("id"),
                    "title": article.get("title"),
                    "author": author,
                    "category": category,
                    "content_length": len(body),
                    "published_at": article.get("published_at"),
                    "slug": article.get("slug"),
                    "reasons": {
                        "professional_title": has_professional_title,
                        "substantial_content": has_substantial_content,
                        "real_author": has_real_author,
                        "valid_category": has_valid_category
                    }
                })
        
        return live_website_candidates
    
    def run_comprehensive_analysis(self):
        """Run comprehensive analysis of the article database"""
        print("🔍 STARTING COMPREHENSIVE ARTICLE DATABASE ANALYSIS")
        print("=" * 70)
        print("Analyzing database to identify real vs test/dummy articles...")
        print()
        
        # Step 1: Get all articles
        articles = self.get_all_articles()
        if not articles:
            print("❌ Failed to retrieve articles from database")
            return
        
        total_articles = len(articles)
        print(f"📊 TOTAL ARTICLES IN DATABASE: {total_articles}")
        print()
        
        # Step 2: Analyze article content and classification
        print("🏷️ ANALYZING ARTICLE CLASSIFICATION...")
        classification = self.analyze_article_titles_and_content(articles)
        
        real_count = len(classification["real_articles"])
        test_count = len(classification["test_articles"])
        suspicious_count = len(classification["suspicious_articles"])
        
        print(f"✅ REAL ARTICLES: {real_count}")
        print(f"🧪 TEST ARTICLES: {test_count}")
        print(f"❓ SUSPICIOUS ARTICLES: {suspicious_count}")
        print()
        
        # Step 3: Show real articles details
        if classification["real_articles"]:
            print("📝 REAL ARTICLES IDENTIFIED:")
            for i, article in enumerate(classification["real_articles"][:10], 1):
                print(f"   {i}. {article['title']}")
                print(f"      Author: {article['author']} | Category: {article['category']}")
                print(f"      Content: {article['content_length']} chars | ID: {article['id'][:8]}...")
                print()
        
        # Step 4: Show test articles
        if classification["test_articles"]:
            print("🧪 TEST ARTICLES IDENTIFIED:")
            for i, article in enumerate(classification["test_articles"][:5], 1):
                print(f"   {i}. {article['title']}")
                print(f"      Reason: {article['reason']}")
                print()
        
        # Step 5: Category distribution analysis
        print("📊 ANALYZING CATEGORY DISTRIBUTION...")
        category_dist = self.analyze_by_category_distribution(articles)
        
        print("Categories with article counts:")
        for category, articles_in_cat in sorted(category_dist.items(), key=lambda x: len(x[1]), reverse=True):
            print(f"   {category}: {len(articles_in_cat)} articles")
        print()
        
        # Step 6: Author analysis
        print("👥 ANALYZING AUTHOR DISTRIBUTION...")
        author_dist = self.analyze_by_author_patterns(articles)
        
        print("Authors with article counts:")
        for author, articles_by_author in sorted(author_dist.items(), key=lambda x: len(x[1]), reverse=True)[:10]:
            print(f"   {author}: {len(articles_by_author)} articles")
        print()
        
        # Step 7: Content quality analysis
        print("⭐ ANALYZING CONTENT QUALITY...")
        quality_analysis = self.analyze_content_quality(articles)
        
        high_quality_count = len(quality_analysis["high_quality"])
        medium_quality_count = len(quality_analysis["medium_quality"])
        low_quality_count = len(quality_analysis["low_quality"])
        
        print(f"   High Quality: {high_quality_count} articles")
        print(f"   Medium Quality: {medium_quality_count} articles")
        print(f"   Low Quality: {low_quality_count} articles")
        print()
        
        # Step 8: Identify likely live website articles
        print("🌐 IDENTIFYING LIVE WEBSITE ARTICLES...")
        live_candidates = self.identify_live_website_articles(articles)
        
        print(f"📱 LIKELY LIVE WEBSITE ARTICLES: {len(live_candidates)}")
        if live_candidates:
            print("Top candidates for live website:")
            for i, article in enumerate(live_candidates[:8], 1):
                print(f"   {i}. {article['title']}")
                print(f"      Author: {article['author']} | Category: {article['category']}")
                print(f"      Content: {article['content_length']} chars")
                reasons = [k for k, v in article['reasons'].items() if v]
                print(f"      Reasons: {', '.join(reasons)}")
                print()
        
        # Step 9: Generate summary and recommendations
        print("=" * 70)
        print("📋 ANALYSIS SUMMARY")
        print("=" * 70)
        
        print(f"🔢 TOTAL ARTICLES IN DATABASE: {total_articles}")
        print(f"✅ IDENTIFIED REAL ARTICLES: {real_count}")
        print(f"🌐 LIKELY LIVE WEBSITE ARTICLES: {len(live_candidates)}")
        print(f"🧪 TEST/DUMMY ARTICLES: {test_count}")
        print(f"❓ SUSPICIOUS/UNCLEAR ARTICLES: {suspicious_count}")
        print()
        
        print("🎯 KEY FINDINGS:")
        if total_articles > 20:
            print(f"   • Database contains {total_articles} articles, significantly more than expected 7-8")
        
        if test_count > 0:
            print(f"   • Found {test_count} test/dummy articles that should be cleaned up")
        
        if len(live_candidates) <= 10:
            print(f"   • Only {len(live_candidates)} articles appear to be real content suitable for live website")
        else:
            print(f"   • Found {len(live_candidates)} articles that could be real content")
        
        print()
        print("💡 RECOMMENDATIONS:")
        if test_count > 0:
            print(f"   • Remove {test_count} test/dummy articles from database")
        
        if suspicious_count > 0:
            print(f"   • Review {suspicious_count} suspicious articles for quality and relevance")
        
        if len(live_candidates) < 8:
            print("   • Current real content matches expected 7-8 articles")
        elif len(live_candidates) > 15:
            print("   • Consider if all identified articles should be on live website")
        
        print()
        
        return {
            "total_articles": total_articles,
            "real_articles": real_count,
            "live_candidates": len(live_candidates),
            "test_articles": test_count,
            "suspicious_articles": suspicious_count,
            "classification": classification,
            "live_website_candidates": live_candidates,
            "category_distribution": category_dist,
            "author_distribution": author_dist,
            "quality_analysis": quality_analysis
        }

def main():
    """Main function to run the analysis"""
    analyzer = ArticleDatabaseAnalyzer()
    results = analyzer.run_comprehensive_analysis()
    
    if results:
        print("✅ Analysis completed successfully!")
        print(f"📊 Check the detailed breakdown above for insights into the {results['total_articles']} articles in your database.")
    else:
        print("❌ Analysis failed - unable to retrieve articles from database")

if __name__ == "__main__":
    main()