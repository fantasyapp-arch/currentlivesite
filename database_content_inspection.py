#!/usr/bin/env python3
"""
Database Content Inspection for Just Urbane Magazine
Comprehensive analysis of articles stored in MongoDB database
"""

import requests
import json
from datetime import datetime
from typing import Dict, Any, List
from collections import Counter

class DatabaseContentInspector:
    def __init__(self, base_url: str = "https://luxury-content-1.preview.emergentagent.com/api"):
        self.base_url = base_url
        self.session = requests.Session()
        self.inspection_results = {}
        
    def log_finding(self, category: str, finding: str, data: Any = None):
        """Log inspection findings"""
        if category not in self.inspection_results:
            self.inspection_results[category] = []
        
        result = {
            "finding": finding,
            "data": data,
            "timestamp": datetime.now().isoformat()
        }
        self.inspection_results[category].append(result)
        print(f"📊 {category}: {finding}")
        if data and isinstance(data, (dict, list)) and len(str(data)) < 200:
            print(f"   Data: {data}")
        print()

    def inspect_database_content(self):
        """Main inspection function to analyze database content"""
        print("🔍 STARTING DATABASE CONTENT INSPECTION")
        print("=" * 60)
        print("Analyzing articles stored in MongoDB database...")
        print()
        
        # 1. Get all articles
        articles = self.get_all_articles()
        if not articles:
            self.log_finding("ERROR", "Failed to retrieve articles from database")
            return
        
        # 2. Analyze article count and basic stats
        self.analyze_article_count(articles)
        
        # 3. Analyze categories and distribution
        self.analyze_categories(articles)
        
        # 4. Analyze article titles and content samples
        self.analyze_content_samples(articles)
        
        # 5. Check featured/trending status
        self.analyze_featured_trending(articles)
        
        # 6. Verify data structure
        self.verify_data_structure(articles)
        
        # 7. Generate comprehensive report
        self.generate_inspection_report()

    def get_all_articles(self) -> List[Dict]:
        """Retrieve all articles from the database"""
        try:
            # Get articles with a high limit to capture all content
            response = self.session.get(f"{self.base_url}/articles?limit=100", timeout=15)
            if response.status_code == 200:
                articles = response.json()
                if isinstance(articles, list):
                    self.log_finding("API_CONNECTION", f"Successfully connected to database - retrieved {len(articles)} articles")
                    return articles
                else:
                    self.log_finding("API_ERROR", f"Invalid response format: {type(articles)}")
                    return []
            else:
                self.log_finding("API_ERROR", f"HTTP {response.status_code}: {response.text}")
                return []
        except Exception as e:
            self.log_finding("CONNECTION_ERROR", f"Failed to connect to database: {str(e)}")
            return []

    def analyze_article_count(self, articles: List[Dict]):
        """Analyze total article count and basic statistics"""
        total_count = len(articles)
        
        # Filter out test articles for real content analysis
        real_articles = [a for a in articles if not self.is_test_article(a)]
        real_count = len(real_articles)
        test_count = total_count - real_count
        
        self.log_finding("ARTICLE_COUNT", f"Total articles in database: {total_count}")
        self.log_finding("CONTENT_BREAKDOWN", f"Real content articles: {real_count}, Test articles: {test_count}")
        
        # Analyze content creation dates
        if articles:
            dates = []
            for article in articles:
                pub_date = article.get("published_at")
                if pub_date:
                    try:
                        # Handle different date formats
                        if isinstance(pub_date, str):
                            if 'T' in pub_date:
                                date_obj = datetime.fromisoformat(pub_date.replace('Z', '+00:00'))
                            else:
                                date_obj = datetime.strptime(pub_date, "%Y-%m-%d")
                        dates.append(date_obj.strftime("%Y-%m"))
                    except:
                        continue
            
            if dates:
                date_distribution = Counter(dates)
                recent_months = list(date_distribution.most_common(3))
                self.log_finding("CONTENT_TIMELINE", f"Recent content creation: {recent_months}")

    def analyze_categories(self, articles: List[Dict]):
        """Analyze category distribution and structure"""
        # Count articles by category
        category_counts = Counter()
        subcategory_counts = Counter()
        category_subcategory_pairs = Counter()
        
        for article in articles:
            category = article.get("category", "unknown").lower()
            subcategory = article.get("subcategory", "").lower()
            
            category_counts[category] += 1
            
            if subcategory:
                subcategory_counts[subcategory] += 1
                category_subcategory_pairs[f"{category}/{subcategory}"] += 1
        
        # Report category distribution
        self.log_finding("CATEGORY_DISTRIBUTION", f"Articles by category: {dict(category_counts.most_common())}")
        
        if subcategory_counts:
            self.log_finding("SUBCATEGORY_DISTRIBUTION", f"Articles by subcategory: {dict(subcategory_counts.most_common())}")
        
        if category_subcategory_pairs:
            self.log_finding("CATEGORY_SUBCATEGORY_PAIRS", f"Category/Subcategory combinations: {dict(category_subcategory_pairs.most_common())}")
        
        # Check for expected categories
        expected_categories = ["fashion", "business", "technology", "finance", "travel", "health", "culture", "art", "entertainment"]
        found_categories = set(category_counts.keys())
        
        matching_categories = found_categories.intersection(expected_categories)
        missing_categories = set(expected_categories) - found_categories
        extra_categories = found_categories - set(expected_categories)
        
        self.log_finding("CATEGORY_ANALYSIS", f"Expected categories found: {list(matching_categories)}")
        if missing_categories:
            self.log_finding("MISSING_CATEGORIES", f"Expected but missing: {list(missing_categories)}")
        if extra_categories:
            self.log_finding("ADDITIONAL_CATEGORIES", f"Additional categories found: {list(extra_categories)}")

    def analyze_content_samples(self, articles: List[Dict]):
        """Analyze article titles and content samples"""
        # Get sample of real articles (not test articles)
        real_articles = [a for a in articles if not self.is_test_article(a)]
        sample_articles = real_articles[:10] if real_articles else articles[:10]
        
        self.log_finding("CONTENT_SAMPLES", f"Analyzing {len(sample_articles)} sample articles:")
        
        for i, article in enumerate(sample_articles, 1):
            title = article.get("title", "No title")
            author = article.get("author_name", "Unknown author")
            category = article.get("category", "No category")
            body_length = len(article.get("body", ""))
            
            # Get content preview (first 100 characters)
            body = article.get("body", "")
            content_preview = body[:100] + "..." if len(body) > 100 else body
            
            sample_info = {
                "title": title,
                "author": author,
                "category": category,
                "content_length": body_length,
                "content_preview": content_preview
            }
            
            self.log_finding(f"SAMPLE_ARTICLE_{i}", f"'{title}' by {author} ({category}) - {body_length} chars", sample_info)
        
        # Analyze content quality metrics
        total_content_length = sum(len(article.get("body", "")) for article in real_articles)
        avg_content_length = total_content_length / len(real_articles) if real_articles else 0
        
        self.log_finding("CONTENT_QUALITY", f"Average article length: {avg_content_length:.0f} characters")
        
        # Check for articles with substantial content
        substantial_articles = [a for a in real_articles if len(a.get("body", "")) > 500]
        self.log_finding("SUBSTANTIAL_CONTENT", f"{len(substantial_articles)}/{len(real_articles)} articles have substantial content (>500 chars)")

    def analyze_featured_trending(self, articles: List[Dict]):
        """Analyze featured and trending article status"""
        featured_count = sum(1 for article in articles if article.get("featured", False))
        trending_count = sum(1 for article in articles if article.get("trending", False))
        premium_count = sum(1 for article in articles if article.get("is_premium", False) or article.get("premium", False))
        
        self.log_finding("FEATURED_ARTICLES", f"Featured articles: {featured_count}")
        self.log_finding("TRENDING_ARTICLES", f"Trending articles: {trending_count}")
        self.log_finding("PREMIUM_ARTICLES", f"Premium articles: {premium_count}")
        
        # Get samples of featured/trending articles
        featured_articles = [a for a in articles if a.get("featured", False)]
        trending_articles = [a for a in articles if a.get("trending", False)]
        
        if featured_articles:
            featured_titles = [a.get("title", "No title") for a in featured_articles[:3]]
            self.log_finding("FEATURED_SAMPLES", f"Featured article titles: {featured_titles}")
        
        if trending_articles:
            trending_titles = [a.get("title", "No title") for a in trending_articles[:3]]
            self.log_finding("TRENDING_SAMPLES", f"Trending article titles: {trending_titles}")

    def verify_data_structure(self, articles: List[Dict]):
        """Verify data structure matches expected format"""
        if not articles:
            self.log_finding("STRUCTURE_ERROR", "No articles to analyze structure")
            return
        
        # Check required fields
        required_fields = ["id", "title", "body", "author_name", "category", "published_at"]
        optional_fields = ["subcategory", "hero_image", "tags", "featured", "trending", "is_premium", "slug", "views"]
        
        field_coverage = {}
        for field in required_fields + optional_fields:
            field_coverage[field] = sum(1 for article in articles if field in article and article[field] is not None)
        
        # Report field coverage
        total_articles = len(articles)
        for field in required_fields:
            coverage = field_coverage.get(field, 0)
            percentage = (coverage / total_articles) * 100
            status = "✅" if percentage >= 90 else "⚠️" if percentage >= 50 else "❌"
            self.log_finding("FIELD_COVERAGE", f"{status} {field}: {coverage}/{total_articles} ({percentage:.1f}%)")
        
        # Check data types and formats
        structure_issues = []
        sample_article = articles[0]
        
        # Check ID format
        article_id = sample_article.get("id")
        if article_id:
            if len(str(article_id)) > 10:  # UUID-like
                self.log_finding("ID_FORMAT", f"Using UUID format: {article_id}")
            else:
                self.log_finding("ID_FORMAT", f"Using short ID format: {article_id}")
        
        # Check for MongoDB ObjectId conversion
        has_underscore_id = any("_id" in article for article in articles[:5])
        if has_underscore_id:
            structure_issues.append("Found '_id' fields - MongoDB ObjectId not properly converted")
        else:
            self.log_finding("MONGODB_CONVERSION", "✅ MongoDB ObjectId properly converted to 'id' field")
        
        # Check image URLs
        articles_with_images = [a for a in articles if a.get("hero_image")]
        if articles_with_images:
            sample_image = articles_with_images[0].get("hero_image")
            if sample_image.startswith("http"):
                self.log_finding("IMAGE_URLS", f"Using external image URLs: {sample_image[:50]}...")
            else:
                self.log_finding("IMAGE_URLS", f"Using relative image paths: {sample_image}")
        
        # Check tags format
        articles_with_tags = [a for a in articles if a.get("tags")]
        if articles_with_tags:
            sample_tags = articles_with_tags[0].get("tags")
            if isinstance(sample_tags, list):
                self.log_finding("TAGS_FORMAT", f"✅ Tags stored as arrays: {sample_tags}")
            else:
                structure_issues.append(f"Tags not stored as arrays: {type(sample_tags)}")
        
        if structure_issues:
            for issue in structure_issues:
                self.log_finding("STRUCTURE_ISSUE", f"❌ {issue}")
        else:
            self.log_finding("DATA_STRUCTURE", "✅ Data structure appears consistent with expected format")

    def is_test_article(self, article: Dict) -> bool:
        """Check if an article is a test article"""
        title = article.get("title", "").lower()
        author = article.get("author_name", "").lower()
        
        test_indicators = [
            "test article", "jwt test", "api testing", "test user",
            "sample article", "demo content", "placeholder"
        ]
        
        return any(indicator in title or indicator in author for indicator in test_indicators)

    def generate_inspection_report(self):
        """Generate comprehensive inspection report"""
        print("\n" + "="*70)
        print("📋 DATABASE CONTENT INSPECTION REPORT")
        print("="*70)
        
        # Summary statistics
        article_findings = self.inspection_results.get("ARTICLE_COUNT", [])
        if article_findings:
            print(f"📊 SUMMARY:")
            for finding in article_findings:
                print(f"   • {finding['finding']}")
        
        content_findings = self.inspection_results.get("CONTENT_BREAKDOWN", [])
        if content_findings:
            for finding in content_findings:
                print(f"   • {finding['finding']}")
        
        print()
        
        # Category analysis
        print("🏷️ CATEGORY ANALYSIS:")
        category_findings = self.inspection_results.get("CATEGORY_DISTRIBUTION", [])
        if category_findings:
            for finding in category_findings:
                print(f"   • {finding['finding']}")
        
        missing_findings = self.inspection_results.get("MISSING_CATEGORIES", [])
        if missing_findings:
            for finding in missing_findings:
                print(f"   ⚠️ {finding['finding']}")
        
        print()
        
        # Content quality
        print("📝 CONTENT QUALITY:")
        quality_findings = self.inspection_results.get("CONTENT_QUALITY", [])
        substantial_findings = self.inspection_results.get("SUBSTANTIAL_CONTENT", [])
        
        for findings in [quality_findings, substantial_findings]:
            if findings:
                for finding in findings:
                    print(f"   • {finding['finding']}")
        
        print()
        
        # Featured/Trending status
        print("⭐ FEATURED & TRENDING STATUS:")
        for category in ["FEATURED_ARTICLES", "TRENDING_ARTICLES", "PREMIUM_ARTICLES"]:
            findings = self.inspection_results.get(category, [])
            if findings:
                for finding in findings:
                    print(f"   • {finding['finding']}")
        
        print()
        
        # Data structure verification
        print("🔧 DATA STRUCTURE VERIFICATION:")
        structure_findings = self.inspection_results.get("DATA_STRUCTURE", [])
        conversion_findings = self.inspection_results.get("MONGODB_CONVERSION", [])
        
        for findings in [structure_findings, conversion_findings]:
            if findings:
                for finding in findings:
                    print(f"   • {finding['finding']}")
        
        # Show any structure issues
        issue_findings = self.inspection_results.get("STRUCTURE_ISSUE", [])
        if issue_findings:
            print("   ISSUES FOUND:")
            for finding in issue_findings:
                print(f"     {finding['finding']}")
        
        print()
        
        # Sample content preview
        print("📖 SAMPLE CONTENT PREVIEW:")
        for i in range(1, 4):  # Show first 3 samples
            sample_findings = self.inspection_results.get(f"SAMPLE_ARTICLE_{i}", [])
            if sample_findings:
                finding = sample_findings[0]
                if finding.get("data"):
                    data = finding["data"]
                    print(f"   {i}. {data['title']}")
                    print(f"      Author: {data['author']} | Category: {data['category']}")
                    print(f"      Length: {data['content_length']} chars")
                    print(f"      Preview: {data['content_preview']}")
                    print()
        
        print("="*70)
        print("✅ DATABASE CONTENT INSPECTION COMPLETED")
        print("="*70)

def main():
    """Main execution function"""
    inspector = DatabaseContentInspector()
    inspector.inspect_database_content()

if __name__ == "__main__":
    main()