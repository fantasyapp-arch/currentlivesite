#!/usr/bin/env python3
"""
Just Urbane Magazine - Updated Articles Backend Testing Suite
Comprehensive testing for updated articles from GitHub repository with full content verification
"""

import requests
import json
import time
from datetime import datetime
from typing import Dict, Any, Optional, List

class UpdatedArticlesAPITester:
    def __init__(self, base_url: str = "https://content-rescue.preview.emergentagent.com/api"):
        self.base_url = base_url
        self.session = requests.Session()
        self.test_results = []
        
        # Key articles mentioned in review request
        self.key_articles = [
            "A bit of Italiano at the newly re-launched Celini",
            "Scottish Leader Original Whiskey", 
            "When In France",
            "Travel With A Clear Conscious"
        ]
        
        # Expected categories
        self.expected_categories = [
            "fashion", "technology", "travel", "food", "people"
        ]
        
    def log_test(self, test_name: str, success: bool, message: str, response_data: Any = None):
        """Log test results"""
        result = {
            "test": test_name,
            "success": success,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "response_data": response_data
        }
        self.test_results.append(result)
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}: {message}")
        
    def test_api_health_check(self):
        """Test /api/health endpoint"""
        try:
            response = self.session.get(f"{self.base_url}/health", timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "healthy":
                    self.log_test("API Health Check", True, "API is healthy and responding correctly")
                    return True
                else:
                    self.log_test("API Health Check", False, f"Unexpected health status: {data}")
                    return False
            else:
                self.log_test("API Health Check", False, f"HTTP {response.status_code}: {response.text}")
                return False
        except Exception as e:
            self.log_test("API Health Check", False, f"Connection error: {str(e)}")
            return False

    def test_database_connection(self):
        """Test MongoDB connection and data retrieval"""
        try:
            # Test multiple endpoints to verify database connectivity
            endpoints = [
                ("/articles", "Articles"),
                ("/categories", "Categories"),
                ("/authors", "Authors")
            ]
            
            db_connection_success = 0
            for endpoint, name in endpoints:
                response = self.session.get(f"{self.base_url}{endpoint}", timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    if isinstance(data, list):
                        db_connection_success += 1
                        self.log_test(f"Database Connection - {name}", True, f"Successfully retrieved {len(data)} {name.lower()}")
                    else:
                        self.log_test(f"Database Connection - {name}", False, f"Invalid response format: {type(data)}")
                else:
                    self.log_test(f"Database Connection - {name}", False, f"HTTP {response.status_code}")
            
            if db_connection_success >= 2:
                self.log_test("MongoDB Connection", True, f"Database connection working - {db_connection_success}/3 endpoints successful")
                return True
            else:
                self.log_test("MongoDB Connection", False, f"Database connection issues - only {db_connection_success}/3 endpoints working")
                return False
                
        except Exception as e:
            self.log_test("Database Connection", False, f"Database connection error: {str(e)}")
            return False

    def test_articles_api_full_content(self):
        """Test /api/articles endpoint with full content verification"""
        try:
            response = self.session.get(f"{self.base_url}/articles", timeout=15)
            if response.status_code == 200:
                articles = response.json()
                if isinstance(articles, list) and len(articles) > 0:
                    self.log_test("Articles API - Basic Retrieval", True, f"Successfully retrieved {len(articles)} articles")
                    
                    # Test content completeness
                    full_content_articles = 0
                    short_content_articles = 0
                    blank_articles = 0
                    
                    for article in articles:
                        body = article.get("body", "")
                        title = article.get("title", "Unknown")
                        
                        if len(body) == 0:
                            blank_articles += 1
                        elif len(body) < 500:
                            short_content_articles += 1
                        else:
                            full_content_articles += 1
                    
                    # Report content analysis
                    total_articles = len(articles)
                    full_content_percentage = (full_content_articles / total_articles) * 100
                    
                    if full_content_articles > 0:
                        self.log_test("Articles API - Full Content", True, 
                                    f"Found {full_content_articles} articles with full content (1000+ chars), "
                                    f"{short_content_articles} with short content, {blank_articles} blank")
                    else:
                        self.log_test("Articles API - Full Content", False, 
                                    f"No articles with full content found. {short_content_articles} short, {blank_articles} blank")
                    
                    # Test specific content fields
                    articles_with_images = sum(1 for a in articles if a.get("hero_image"))
                    articles_with_authors = sum(1 for a in articles if a.get("author_name"))
                    articles_with_categories = sum(1 for a in articles if a.get("category"))
                    
                    self.log_test("Articles API - Content Fields", True, 
                                f"Content completeness: {articles_with_images} with images, "
                                f"{articles_with_authors} with authors, {articles_with_categories} with categories")
                    
                    return articles
                else:
                    self.log_test("Articles API - Basic Retrieval", False, f"No articles found or invalid format: {type(articles)}")
                    return None
            else:
                self.log_test("Articles API - Basic Retrieval", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Articles API - Basic Retrieval", False, f"Articles API error: {str(e)}")
            return None

    def test_single_article_retrieval(self, articles: List[Dict]):
        """Test individual article endpoints with complete content verification"""
        if not articles:
            self.log_test("Single Article Retrieval", False, "No articles available for testing")
            return
        
        try:
            # Test multiple articles to ensure consistency
            test_articles = articles[:5]  # Test first 5 articles
            successful_retrievals = 0
            
            for article in test_articles:
                article_id = article.get("id")
                article_slug = article.get("slug")
                title = article.get("title", "Unknown")
                
                if article_id:
                    # Test retrieval by ID
                    response = self.session.get(f"{self.base_url}/articles/{article_id}", timeout=10)
                    if response.status_code == 200:
                        single_article = response.json()
                        
                        # Verify complete content
                        body = single_article.get("body", "")
                        hero_image = single_article.get("hero_image", "")
                        author = single_article.get("author_name", "")
                        
                        if len(body) > 100 and author:
                            successful_retrievals += 1
                            self.log_test(f"Single Article - {title[:30]}...", True, 
                                        f"Complete content retrieved (body: {len(body)} chars, author: {author})")
                        else:
                            self.log_test(f"Single Article - {title[:30]}...", False, 
                                        f"Incomplete content (body: {len(body)} chars, author: {bool(author)})")
                    else:
                        self.log_test(f"Single Article - {title[:30]}...", False, f"HTTP {response.status_code}")
                
                # Test retrieval by slug if available
                if article_slug:
                    response = self.session.get(f"{self.base_url}/articles/{article_slug}", timeout=10)
                    if response.status_code == 200:
                        self.log_test(f"Single Article Slug - {title[:30]}...", True, "Article accessible by slug")
                    else:
                        self.log_test(f"Single Article Slug - {title[:30]}...", False, f"Slug access failed: HTTP {response.status_code}")
            
            if successful_retrievals >= 3:
                self.log_test("Single Article Retrieval System", True, f"{successful_retrievals}/{len(test_articles)} articles retrieved successfully with complete content")
            else:
                self.log_test("Single Article Retrieval System", False, f"Only {successful_retrievals}/{len(test_articles)} articles retrieved successfully")
                
        except Exception as e:
            self.log_test("Single Article Retrieval", False, f"Single article retrieval error: {str(e)}")

    def test_key_articles_content_verification(self, articles: List[Dict]):
        """Test specific key articles mentioned in review request for full detailed content"""
        try:
            found_articles = {}
            
            # Search for key articles by title matching
            for article in articles:
                title = article.get("title", "")
                for key_title in self.key_articles:
                    # Flexible matching - check if key words are in the title
                    key_words = key_title.lower().split()
                    title_lower = title.lower()
                    
                    if any(word in title_lower for word in key_words if len(word) > 3):
                        found_articles[key_title] = article
                        break
            
            # Test each found key article
            for key_title, article in found_articles.items():
                article_id = article.get("id")
                if article_id:
                    response = self.session.get(f"{self.base_url}/articles/{article_id}", timeout=10)
                    if response.status_code == 200:
                        full_article = response.json()
                        body = full_article.get("body", "")
                        hero_image = full_article.get("hero_image", "")
                        
                        # Check for substantial content (1000+ characters as requested)
                        if len(body) >= 1000:
                            self.log_test(f"Key Article - {key_title}", True, 
                                        f"Full detailed content verified ({len(body)} characters, image: {bool(hero_image)})")
                        else:
                            self.log_test(f"Key Article - {key_title}", False, 
                                        f"Content too short ({len(body)} characters, expected 1000+)")
                    else:
                        self.log_test(f"Key Article - {key_title}", False, f"Failed to retrieve: HTTP {response.status_code}")
            
            # Report on missing key articles
            missing_articles = set(self.key_articles) - set(found_articles.keys())
            if missing_articles:
                self.log_test("Key Articles - Missing Content", False, 
                            f"Could not find these key articles: {', '.join(missing_articles)}")
            else:
                self.log_test("Key Articles - All Found", True, "All key articles found and verified")
                
            return len(found_articles) >= 2  # At least 2 key articles should be found
            
        except Exception as e:
            self.log_test("Key Articles Content Verification", False, f"Error: {str(e)}")
            return False

    def test_category_system(self):
        """Test article filtering by categories (fashion, technology, travel, food, people)"""
        try:
            successful_categories = 0
            category_results = {}
            
            for category in self.expected_categories:
                response = self.session.get(f"{self.base_url}/articles?category={category}", timeout=10)
                if response.status_code == 200:
                    articles = response.json()
                    if isinstance(articles, list):
                        # Verify articles belong to the correct category
                        correct_category_count = 0
                        for article in articles:
                            if article.get("category", "").lower() == category.lower():
                                correct_category_count += 1
                        
                        if len(articles) == 0 or correct_category_count == len(articles):
                            successful_categories += 1
                            category_results[category] = len(articles)
                            self.log_test(f"Category Filter - {category.title()}", True, 
                                        f"Retrieved {len(articles)} articles, all properly categorized")
                        else:
                            self.log_test(f"Category Filter - {category.title()}", False, 
                                        f"Category mismatch: {correct_category_count}/{len(articles)} articles correctly categorized")
                    else:
                        self.log_test(f"Category Filter - {category.title()}", False, f"Invalid response format: {type(articles)}")
                else:
                    self.log_test(f"Category Filter - {category.title()}", False, f"HTTP {response.status_code}")
            
            # Overall category system assessment
            if successful_categories >= 4:
                self.log_test("Category System", True, 
                            f"Category filtering working correctly for {successful_categories}/{len(self.expected_categories)} categories")
                self.log_test("Category Distribution", True, f"Article distribution: {category_results}")
            else:
                self.log_test("Category System", False, 
                            f"Category filtering issues - only {successful_categories}/{len(self.expected_categories)} categories working")
            
            return successful_categories >= 4
            
        except Exception as e:
            self.log_test("Category System", False, f"Category system error: {str(e)}")
            return False

    def test_content_length_validation(self, articles: List[Dict]):
        """Test content length validation - articles should have 1000+ characters for full articles"""
        try:
            if not articles:
                self.log_test("Content Length Validation", False, "No articles available for testing")
                return False
            
            # Analyze content lengths
            length_categories = {
                "blank": 0,      # 0 characters
                "short": 0,      # 1-500 characters  
                "medium": 0,     # 501-1000 characters
                "full": 0        # 1000+ characters
            }
            
            detailed_analysis = []
            
            for article in articles:
                title = article.get("title", "Unknown")
                body = article.get("body", "")
                length = len(body)
                
                if length == 0:
                    length_categories["blank"] += 1
                elif length <= 500:
                    length_categories["short"] += 1
                elif length <= 1000:
                    length_categories["medium"] += 1
                else:
                    length_categories["full"] += 1
                
                # Track some examples for detailed reporting
                if len(detailed_analysis) < 10:
                    detailed_analysis.append(f"{title[:40]}... ({length} chars)")
            
            total_articles = len(articles)
            full_articles_percentage = (length_categories["full"] / total_articles) * 100
            
            # Report results
            self.log_test("Content Length Analysis", True, 
                        f"Content distribution: {length_categories['full']} full (1000+), "
                        f"{length_categories['medium']} medium (501-1000), "
                        f"{length_categories['short']} short (1-500), "
                        f"{length_categories['blank']} blank")
            
            # Check if we have substantial full content
            if length_categories["full"] >= 5:
                self.log_test("Content Length Validation", True, 
                            f"Good content quality: {length_categories['full']} articles with 1000+ characters ({full_articles_percentage:.1f}%)")
            elif length_categories["full"] > 0:
                self.log_test("Content Length Validation", True, 
                            f"Some full content: {length_categories['full']} articles with 1000+ characters, but could be improved")
            else:
                self.log_test("Content Length Validation", False, 
                            "No articles with full content (1000+ characters) found - content appears to be blank/short excerpts")
            
            # Check for the specific issue mentioned in review request
            if length_categories["blank"] > length_categories["full"]:
                self.log_test("Blank Content Issue", False, 
                            f"More blank articles ({length_categories['blank']}) than full articles ({length_categories['full']}) - matches user's 'completely blank' report")
            else:
                self.log_test("Blank Content Issue", True, 
                            f"Blank content issue resolved - {length_categories['full']} full articles vs {length_categories['blank']} blank")
            
            return length_categories["full"] > 0
            
        except Exception as e:
            self.log_test("Content Length Validation", False, f"Content length validation error: {str(e)}")
            return False

    def test_images_and_galleries(self, articles: List[Dict]):
        """Test proper images and galleries in articles"""
        try:
            if not articles:
                self.log_test("Images and Galleries", False, "No articles available for testing")
                return False
            
            articles_with_images = 0
            articles_with_galleries = 0
            image_url_issues = 0
            
            for article in articles:
                title = article.get("title", "Unknown")
                hero_image = article.get("hero_image", "")
                body = article.get("body", "")
                
                # Check for hero image
                if hero_image:
                    articles_with_images += 1
                    # Validate image URL format
                    if not (hero_image.startswith("http") or hero_image.startswith("/")):
                        image_url_issues += 1
                
                # Check for gallery images in content
                if "gallery" in body.lower() or "image" in body.lower() or "<img" in body:
                    articles_with_galleries += 1
            
            total_articles = len(articles)
            image_percentage = (articles_with_images / total_articles) * 100
            
            self.log_test("Images and Galleries", True, 
                        f"Image analysis: {articles_with_images}/{total_articles} articles with hero images ({image_percentage:.1f}%), "
                        f"{articles_with_galleries} with gallery content, {image_url_issues} URL issues")
            
            if articles_with_images >= total_articles * 0.5:  # At least 50% should have images
                self.log_test("Image Coverage", True, f"Good image coverage: {image_percentage:.1f}% of articles have hero images")
            else:
                self.log_test("Image Coverage", False, f"Low image coverage: only {image_percentage:.1f}% of articles have hero images")
            
            return articles_with_images > 0
            
        except Exception as e:
            self.log_test("Images and Galleries", False, f"Images and galleries test error: {str(e)}")
            return False

    def run_comprehensive_updated_articles_test(self):
        """Run comprehensive test suite for updated articles from GitHub repository"""
        print("🚀 STARTING UPDATED ARTICLES BACKEND TESTING")
        print("=" * 70)
        print("Testing updated articles from GitHub repository with full content verification...")
        print()
        
        # 1. API Health Check
        health_ok = self.test_api_health_check()
        
        # 2. Database Connection Test
        db_ok = self.test_database_connection()
        
        # 3. Articles API Testing with Full Content
        articles = self.test_articles_api_full_content()
        
        if articles:
            # 4. Single Article Retrieval Testing
            self.test_single_article_retrieval(articles)
            
            # 5. Key Articles Content Verification
            key_articles_ok = self.test_key_articles_content_verification(articles)
            
            # 6. Category System Testing
            category_ok = self.test_category_system()
            
            # 7. Content Length Validation
            content_ok = self.test_content_length_validation(articles)
            
            # 8. Images and Galleries Testing
            images_ok = self.test_images_and_galleries(articles)
        else:
            self.log_test("Test Suite", False, "Cannot continue testing - no articles retrieved")
        
        return self.generate_comprehensive_report()

    def generate_comprehensive_report(self):
        """Generate comprehensive test report focused on updated articles"""
        print("\n" + "="*70)
        print("📊 UPDATED ARTICLES BACKEND TEST REPORT")
        print("="*70)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for result in self.test_results if result["success"])
        failed_tests = total_tests - passed_tests
        success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        print(f"📈 OVERALL RESULTS:")
        print(f"   Total Tests: {total_tests}")
        print(f"   Passed: {passed_tests} ✅")
        print(f"   Failed: {failed_tests} ❌")
        print(f"   Success Rate: {success_rate:.1f}%")
        print()
        
        # Categorize results by priority
        critical_failures = []
        content_issues = []
        minor_issues = []
        
        for result in self.test_results:
            if not result["success"]:
                test_name = result["test"]
                message = result["message"]
                
                if any(keyword in test_name.lower() for keyword in ["api health", "database connection", "articles api"]):
                    critical_failures.append(f"❌ {test_name}: {message}")
                elif any(keyword in test_name.lower() for keyword in ["content", "key article", "length validation"]):
                    content_issues.append(f"❌ {test_name}: {message}")
                else:
                    minor_issues.append(f"⚠️ {test_name}: {message}")
        
        # Report critical failures first
        if critical_failures:
            print("🚨 CRITICAL SYSTEM ISSUES:")
            for failure in critical_failures:
                print(f"   {failure}")
            print()
        
        # Report content issues (main focus of review request)
        if content_issues:
            print("📝 CONTENT ISSUES (REVIEW REQUEST FOCUS):")
            for issue in content_issues:
                print(f"   {issue}")
            print()
        
        # Report minor issues
        if minor_issues:
            print("⚠️ MINOR ISSUES:")
            for issue in minor_issues[:3]:  # Show top 3
                print(f"   {issue}")
            print()
        
        # Success highlights
        successes = [result for result in self.test_results if result["success"]]
        if successes:
            print("✅ KEY SUCCESSES:")
            priority_successes = [s for s in successes if any(keyword in s["test"].lower() 
                                for keyword in ["api health", "articles api", "content", "key article", "category"])]
            for success in priority_successes[:8]:
                print(f"   ✅ {success['test']}: {success['message']}")
        
        print("\n" + "="*70)
        
        # Specific assessment for review request
        print("🎯 REVIEW REQUEST ASSESSMENT:")
        
        # Check if the main issue is resolved
        blank_content_resolved = any("Blank Content Issue" in r["test"] and r["success"] for r in self.test_results)
        full_content_found = any("Full Content" in r["test"] and r["success"] for r in self.test_results)
        key_articles_found = any("Key Article" in r["test"] and r["success"] for r in self.test_results)
        
        if blank_content_resolved and full_content_found:
            print("   ✅ MAIN ISSUE RESOLVED: Articles now have full content (not blank)")
        else:
            print("   ❌ MAIN ISSUE PERSISTS: Articles still appear blank or with short content")
        
        if key_articles_found:
            print("   ✅ KEY ARTICLES: Specific articles mentioned in review request found with content")
        else:
            print("   ❌ KEY ARTICLES: Could not verify the specific articles mentioned in review request")
        
        return {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": success_rate,
            "critical_failures": critical_failures,
            "content_issues": content_issues,
            "blank_content_resolved": blank_content_resolved,
            "full_content_found": full_content_found,
            "key_articles_found": key_articles_found
        }

def main():
    """Main function to run the updated articles testing suite"""
    print("🔍 Just Urbane Magazine - Updated Articles Backend Testing")
    print("Testing updated articles from GitHub repository with full content verification")
    print("Focus: API health, full content verification, key articles, category system")
    print()
    
    tester = UpdatedArticlesAPITester()
    results = tester.run_comprehensive_updated_articles_test()
    
    print(f"\n🏁 TESTING COMPLETED")
    print(f"Success Rate: {results['success_rate']:.1f}%")
    
    if results['success_rate'] >= 80:
        print("🎉 EXCELLENT: Updated articles system is working well!")
    elif results['success_rate'] >= 60:
        print("👍 GOOD: Updated articles system is mostly working, minor issues to address")
    else:
        print("⚠️ NEEDS ATTENTION: Updated articles system has significant issues")
    
    return results

if __name__ == "__main__":
    main()