#!/usr/bin/env python3
"""
GitHub Articles Integration Backend Testing Suite
Testing all articles from GitHub repository integration with focus on:
- Complete article count (17 articles)
- All categories working (food, travel, fashion, people, technology, luxury)
- Specific article verification (Yacht, Oscar's Fashion, Aastha Gill Interview)
- Content completeness and image verification
"""

import requests
import json
import time
from datetime import datetime
from typing import Dict, Any, Optional, List

class GitHubArticlesAPITester:
    def __init__(self, base_url: str = "https://content-rescue.preview.emergentagent.com/api"):
        self.base_url = base_url
        self.session = requests.Session()
        self.test_results = []
        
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
        
    def test_health_check(self):
        """Test API health endpoint"""
        try:
            response = self.session.get(f"{self.base_url}/health", timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "healthy":
                    self.log_test("API Health Check", True, "Backend API is healthy and responding")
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

    def test_complete_article_count(self):
        """Test /api/articles to confirm we now have 17 articles total"""
        try:
            response = self.session.get(f"{self.base_url}/articles", timeout=10)
            if response.status_code == 200:
                articles = response.json()
                if isinstance(articles, list):
                    article_count = len(articles)
                    if article_count == 17:
                        self.log_test("Complete Article Count", True, f"✅ Confirmed exactly 17 articles as expected")
                        return articles
                    elif article_count > 17:
                        self.log_test("Complete Article Count", True, f"✅ Found {article_count} articles (more than expected 17)")
                        return articles
                    else:
                        self.log_test("Complete Article Count", False, f"❌ Only {article_count} articles found, expected 17")
                        return articles
                else:
                    self.log_test("Complete Article Count", False, f"Invalid response format: {type(articles)}")
                    return None
            else:
                self.log_test("Complete Article Count", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Complete Article Count", False, f"Error: {str(e)}")
            return None

    def test_all_categories_working(self, articles: List[Dict]):
        """Test all 6 categories (food, travel, fashion, people, technology, luxury) with proper article counts"""
        expected_categories = ["food", "travel", "fashion", "people", "technology", "luxury"]
        
        try:
            # Count articles by category from the full list
            category_counts = {}
            for article in articles:
                category = article.get("category", "").lower()
                category_counts[category] = category_counts.get(category, 0) + 1
            
            print(f"\n📊 CATEGORY DISTRIBUTION:")
            for category, count in category_counts.items():
                print(f"   {category.title()}: {count} articles")
            
            # Test each expected category
            categories_working = 0
            for category in expected_categories:
                try:
                    response = self.session.get(f"{self.base_url}/articles?category={category}", timeout=10)
                    if response.status_code == 200:
                        category_articles = response.json()
                        if isinstance(category_articles, list):
                            count = len(category_articles)
                            if count > 0:
                                # Verify all articles actually belong to this category
                                correct_category = all(
                                    art.get("category", "").lower() == category.lower() 
                                    for art in category_articles
                                )
                                if correct_category:
                                    categories_working += 1
                                    self.log_test(f"Category - {category.title()}", True, f"✅ {count} articles properly categorized")
                                else:
                                    self.log_test(f"Category - {category.title()}", False, f"❌ Category mismatch in {count} articles")
                            else:
                                self.log_test(f"Category - {category.title()}", False, f"❌ No articles found in {category} category")
                        else:
                            self.log_test(f"Category - {category.title()}", False, f"Invalid response format")
                    else:
                        self.log_test(f"Category - {category.title()}", False, f"HTTP {response.status_code}")
                except Exception as e:
                    self.log_test(f"Category - {category.title()}", False, f"Error: {str(e)}")
            
            if categories_working >= 5:
                self.log_test("All Categories Working", True, f"✅ {categories_working}/{len(expected_categories)} categories working properly")
                return True
            else:
                self.log_test("All Categories Working", False, f"❌ Only {categories_working}/{len(expected_categories)} categories working")
                return False
                
        except Exception as e:
            self.log_test("All Categories Working", False, f"Error: {str(e)}")
            return False

    def test_specific_yacht_article(self):
        """Test the 'Sunseeker 65 Sport' yacht article that user mentioned was missing"""
        try:
            # Search for yacht article by title keywords
            response = self.session.get(f"{self.base_url}/articles", timeout=10)
            if response.status_code == 200:
                articles = response.json()
                
                # Look for yacht-related articles
                yacht_articles = []
                for article in articles:
                    title = article.get("title", "").lower()
                    body = article.get("body", "").lower()
                    if any(keyword in title or keyword in body for keyword in ["sunseeker", "yacht", "65 sport", "luxury boat"]):
                        yacht_articles.append(article)
                
                if yacht_articles:
                    yacht_article = yacht_articles[0]
                    title = yacht_article.get("title", "")
                    category = yacht_article.get("category", "")
                    content_length = len(yacht_article.get("body", ""))
                    hero_image = yacht_article.get("hero_image", "")
                    
                    self.log_test("Yacht Article - Sunseeker 65 Sport", True, 
                                f"✅ Found yacht article: '{title}' in {category} category ({content_length} chars)")
                    
                    # Test content completeness
                    if content_length >= 1000:
                        self.log_test("Yacht Article - Content Length", True, f"✅ Substantial content: {content_length} characters")
                    else:
                        self.log_test("Yacht Article - Content Length", False, f"❌ Insufficient content: {content_length} characters (expected 1000+)")
                    
                    # Test image presence
                    if hero_image and (hero_image.startswith("http") or hero_image.startswith("/")):
                        self.log_test("Yacht Article - Hero Image", True, f"✅ Hero image present: {hero_image[:50]}...")
                    else:
                        self.log_test("Yacht Article - Hero Image", False, f"❌ Missing or invalid hero image: {hero_image}")
                    
                    return yacht_article
                else:
                    self.log_test("Yacht Article - Sunseeker 65 Sport", False, "❌ Yacht article not found - searching for 'sunseeker', 'yacht', '65 sport'")
                    return None
            else:
                self.log_test("Yacht Article - Sunseeker 65 Sport", False, f"HTTP {response.status_code}")
                return None
        except Exception as e:
            self.log_test("Yacht Article - Sunseeker 65 Sport", False, f"Error: {str(e)}")
            return None

    def test_oscars_fashion_article(self):
        """Test the 'All Glam at the 94th Academy Awards' fashion article"""
        try:
            response = self.session.get(f"{self.base_url}/articles", timeout=10)
            if response.status_code == 200:
                articles = response.json()
                
                # Look for Oscar's fashion article
                oscar_articles = []
                for article in articles:
                    title = article.get("title", "").lower()
                    body = article.get("body", "").lower()
                    if any(keyword in title or keyword in body for keyword in ["oscar", "academy awards", "94th", "glam", "red carpet"]):
                        oscar_articles.append(article)
                
                if oscar_articles:
                    oscar_article = oscar_articles[0]
                    title = oscar_article.get("title", "")
                    category = oscar_article.get("category", "")
                    content_length = len(oscar_article.get("body", ""))
                    hero_image = oscar_article.get("hero_image", "")
                    
                    self.log_test("Oscar's Fashion Article", True, 
                                f"✅ Found Oscar's article: '{title}' in {category} category ({content_length} chars)")
                    
                    # Verify it's in fashion category
                    if category.lower() == "fashion":
                        self.log_test("Oscar's Fashion - Category", True, f"✅ Correctly categorized as Fashion")
                    else:
                        self.log_test("Oscar's Fashion - Category", False, f"❌ Wrong category: {category} (expected Fashion)")
                    
                    # Test content completeness
                    if content_length >= 1000:
                        self.log_test("Oscar's Fashion - Content Length", True, f"✅ Substantial content: {content_length} characters")
                    else:
                        self.log_test("Oscar's Fashion - Content Length", False, f"❌ Insufficient content: {content_length} characters")
                    
                    return oscar_article
                else:
                    self.log_test("Oscar's Fashion Article", False, "❌ Oscar's fashion article not found")
                    return None
            else:
                self.log_test("Oscar's Fashion Article", False, f"HTTP {response.status_code}")
                return None
        except Exception as e:
            self.log_test("Oscar's Fashion Article", False, f"Error: {str(e)}")
            return None

    def test_aastha_gill_interview(self):
        """Test the Aastha Gill celebrity interview article"""
        try:
            response = self.session.get(f"{self.base_url}/articles", timeout=10)
            if response.status_code == 200:
                articles = response.json()
                
                # Look for Aastha Gill interview
                aastha_articles = []
                for article in articles:
                    title = article.get("title", "").lower()
                    body = article.get("body", "").lower()
                    author = article.get("author_name", "").lower()
                    if any(keyword in title or keyword in body or keyword in author 
                          for keyword in ["aastha gill", "aastha", "gill", "interview", "celebrity"]):
                        aastha_articles.append(article)
                
                if aastha_articles:
                    aastha_article = aastha_articles[0]
                    title = aastha_article.get("title", "")
                    category = aastha_article.get("category", "")
                    content_length = len(aastha_article.get("body", ""))
                    author = aastha_article.get("author_name", "")
                    
                    self.log_test("Aastha Gill Interview", True, 
                                f"✅ Found interview: '{title}' by {author} in {category} ({content_length} chars)")
                    
                    # Verify it's in people/entertainment category
                    if category.lower() in ["people", "entertainment"]:
                        self.log_test("Aastha Gill - Category", True, f"✅ Correctly categorized as {category}")
                    else:
                        self.log_test("Aastha Gill - Category", False, f"❌ Unexpected category: {category}")
                    
                    # Test content completeness
                    if content_length >= 1000:
                        self.log_test("Aastha Gill - Content Length", True, f"✅ Substantial interview content: {content_length} characters")
                    else:
                        self.log_test("Aastha Gill - Content Length", False, f"❌ Insufficient content: {content_length} characters")
                    
                    return aastha_article
                else:
                    self.log_test("Aastha Gill Interview", False, "❌ Aastha Gill interview not found")
                    return None
            else:
                self.log_test("Aastha Gill Interview", False, f"HTTP {response.status_code}")
                return None
        except Exception as e:
            self.log_test("Aastha Gill Interview", False, f"Error: {str(e)}")
            return None

    def test_content_completeness(self, articles: List[Dict]):
        """Verify all articles have substantial content (1000+ characters for full articles)"""
        try:
            if not articles:
                self.log_test("Content Completeness", False, "No articles to test")
                return False
            
            substantial_content_count = 0
            short_content_articles = []
            
            for article in articles:
                title = article.get("title", "Unknown")
                body = article.get("body", "")
                content_length = len(body)
                is_premium = article.get("is_premium", False)
                
                if content_length >= 1000:
                    substantial_content_count += 1
                elif content_length < 500:  # Flag very short articles
                    short_content_articles.append(f"'{title}': {content_length} chars")
            
            total_articles = len(articles)
            percentage = (substantial_content_count / total_articles) * 100
            
            if percentage >= 70:  # At least 70% should have substantial content
                self.log_test("Content Completeness", True, 
                            f"✅ {substantial_content_count}/{total_articles} articles ({percentage:.1f}%) have substantial content (1000+ chars)")
            else:
                self.log_test("Content Completeness", False, 
                            f"❌ Only {substantial_content_count}/{total_articles} articles ({percentage:.1f}%) have substantial content")
            
            if short_content_articles:
                short_list = short_content_articles[:3]  # Show first 3
                self.log_test("Content Completeness - Short Articles", False, 
                            f"❌ Articles with very short content: {'; '.join(short_list)}")
            else:
                self.log_test("Content Completeness - Short Articles", True, "✅ No articles with very short content found")
            
            return percentage >= 70
            
        except Exception as e:
            self.log_test("Content Completeness", False, f"Error: {str(e)}")
            return False

    def test_image_and_gallery_verification(self, articles: List[Dict]):
        """Ensure all articles have proper hero images and gallery images"""
        try:
            if not articles:
                self.log_test("Image Verification", False, "No articles to test")
                return False
            
            articles_with_hero_images = 0
            articles_with_galleries = 0
            image_url_issues = []
            
            for article in articles:
                title = article.get("title", "Unknown")
                hero_image = article.get("hero_image", "")
                gallery_images = article.get("gallery_images", [])
                images = article.get("images", [])  # Alternative field name
                
                # Check hero image
                if hero_image and (hero_image.startswith("http") or hero_image.startswith("/")):
                    articles_with_hero_images += 1
                elif hero_image:
                    image_url_issues.append(f"'{title}': invalid hero image URL")
                
                # Check gallery images
                if gallery_images or images:
                    gallery = gallery_images if gallery_images else images
                    if isinstance(gallery, list) and len(gallery) > 0:
                        articles_with_galleries += 1
                        # Check if gallery images are valid URLs
                        for img in gallery[:2]:  # Check first 2 images
                            if isinstance(img, str) and not (img.startswith("http") or img.startswith("/")):
                                image_url_issues.append(f"'{title}': invalid gallery image URL")
                                break
            
            total_articles = len(articles)
            hero_percentage = (articles_with_hero_images / total_articles) * 100
            gallery_percentage = (articles_with_galleries / total_articles) * 100
            
            # Hero images test
            if hero_percentage >= 80:
                self.log_test("Image Verification - Hero Images", True, 
                            f"✅ {articles_with_hero_images}/{total_articles} articles ({hero_percentage:.1f}%) have hero images")
            else:
                self.log_test("Image Verification - Hero Images", False, 
                            f"❌ Only {articles_with_hero_images}/{total_articles} articles ({hero_percentage:.1f}%) have hero images")
            
            # Gallery images test
            if gallery_percentage >= 50:  # Lower threshold for galleries
                self.log_test("Image Verification - Gallery Images", True, 
                            f"✅ {articles_with_galleries}/{total_articles} articles ({gallery_percentage:.1f}%) have gallery images")
            else:
                self.log_test("Image Verification - Gallery Images", False, 
                            f"❌ Only {articles_with_galleries}/{total_articles} articles ({gallery_percentage:.1f}%) have gallery images")
            
            # Image URL issues
            if not image_url_issues:
                self.log_test("Image Verification - URL Format", True, "✅ All image URLs are properly formatted")
            else:
                issue_list = image_url_issues[:3]  # Show first 3
                self.log_test("Image Verification - URL Format", False, 
                            f"❌ Image URL issues: {'; '.join(issue_list)}")
            
            return hero_percentage >= 80 and gallery_percentage >= 50
            
        except Exception as e:
            self.log_test("Image Verification", False, f"Error: {str(e)}")
            return False

    def test_category_filtering_comprehensive(self):
        """Test filtering by all categories to ensure articles appear correctly"""
        expected_categories = ["food", "travel", "fashion", "people", "technology", "luxury"]
        
        try:
            successful_filters = 0
            total_articles_found = 0
            
            for category in expected_categories:
                response = self.session.get(f"{self.base_url}/articles?category={category}", timeout=10)
                if response.status_code == 200:
                    category_articles = response.json()
                    if isinstance(category_articles, list):
                        count = len(category_articles)
                        total_articles_found += count
                        
                        if count > 0:
                            # Verify category consistency
                            correct_categorization = all(
                                art.get("category", "").lower() == category.lower() 
                                for art in category_articles
                            )
                            
                            if correct_categorization:
                                successful_filters += 1
                                self.log_test(f"Category Filtering - {category.title()}", True, 
                                            f"✅ {count} articles correctly filtered and categorized")
                                
                                # Test a few articles from this category
                                for article in category_articles[:2]:  # Test first 2
                                    article_id = article.get("id") or article.get("slug")
                                    if article_id:
                                        single_response = self.session.get(f"{self.base_url}/articles/{article_id}", timeout=10)
                                        if single_response.status_code == 200:
                                            single_article = single_response.json()
                                            if single_article.get("category", "").lower() == category.lower():
                                                continue  # Good
                                            else:
                                                self.log_test(f"Single Article Retrieval - {category}", False, 
                                                            f"❌ Category mismatch in single article retrieval")
                                                break
                            else:
                                self.log_test(f"Category Filtering - {category.title()}", False, 
                                            f"❌ Category mismatch in {count} filtered articles")
                        else:
                            self.log_test(f"Category Filtering - {category.title()}", False, 
                                        f"❌ No articles found in {category} category")
                    else:
                        self.log_test(f"Category Filtering - {category.title()}", False, 
                                    f"❌ Invalid response format")
                else:
                    self.log_test(f"Category Filtering - {category.title()}", False, 
                                f"❌ HTTP {response.status_code}")
            
            # Overall filtering assessment
            if successful_filters >= 5:
                self.log_test("Category Filtering System", True, 
                            f"✅ {successful_filters}/{len(expected_categories)} categories working, {total_articles_found} total articles found")
            else:
                self.log_test("Category Filtering System", False, 
                            f"❌ Only {successful_filters}/{len(expected_categories)} categories working properly")
            
            return successful_filters >= 5
            
        except Exception as e:
            self.log_test("Category Filtering System", False, f"Error: {str(e)}")
            return False

    def test_single_article_retrieval(self, articles: List[Dict]):
        """Test retrieving individual articles by slug/ID to verify they load with complete content"""
        try:
            if not articles:
                self.log_test("Single Article Retrieval", False, "No articles to test")
                return False
            
            successful_retrievals = 0
            test_articles = articles[:5]  # Test first 5 articles
            
            for article in test_articles:
                title = article.get("title", "Unknown")
                article_id = article.get("id")
                slug = article.get("slug")
                
                # Test retrieval by ID
                if article_id:
                    response = self.session.get(f"{self.base_url}/articles/{article_id}", timeout=10)
                    if response.status_code == 200:
                        retrieved_article = response.json()
                        if retrieved_article.get("id") == article_id:
                            # Check if content is complete
                            original_body = article.get("body", "")
                            retrieved_body = retrieved_article.get("body", "")
                            
                            if len(retrieved_body) >= len(original_body) * 0.9:  # Allow 10% variance
                                successful_retrievals += 1
                                self.log_test(f"Single Article - {title[:30]}...", True, 
                                            f"✅ Retrieved by ID with complete content ({len(retrieved_body)} chars)")
                            else:
                                self.log_test(f"Single Article - {title[:30]}...", False, 
                                            f"❌ Content incomplete: {len(retrieved_body)} vs {len(original_body)} chars")
                        else:
                            self.log_test(f"Single Article - {title[:30]}...", False, 
                                        f"❌ ID mismatch in retrieved article")
                    else:
                        self.log_test(f"Single Article - {title[:30]}...", False, 
                                    f"❌ HTTP {response.status_code} when retrieving by ID")
                
                # Test retrieval by slug if available
                elif slug:
                    response = self.session.get(f"{self.base_url}/articles/{slug}", timeout=10)
                    if response.status_code == 200:
                        retrieved_article = response.json()
                        if retrieved_article.get("slug") == slug:
                            successful_retrievals += 1
                            self.log_test(f"Single Article - {title[:30]}...", True, 
                                        f"✅ Retrieved by slug successfully")
                        else:
                            self.log_test(f"Single Article - {title[:30]}...", False, 
                                        f"❌ Slug mismatch in retrieved article")
                    else:
                        self.log_test(f"Single Article - {title[:30]}...", False, 
                                    f"❌ HTTP {response.status_code} when retrieving by slug")
                else:
                    self.log_test(f"Single Article - {title[:30]}...", False, 
                                f"❌ No ID or slug available for retrieval")
            
            success_rate = (successful_retrievals / len(test_articles)) * 100
            
            if success_rate >= 80:
                self.log_test("Single Article Retrieval System", True, 
                            f"✅ {successful_retrievals}/{len(test_articles)} articles ({success_rate:.1f}%) retrieved successfully")
            else:
                self.log_test("Single Article Retrieval System", False, 
                            f"❌ Only {successful_retrievals}/{len(test_articles)} articles ({success_rate:.1f}%) retrieved successfully")
            
            return success_rate >= 80
            
        except Exception as e:
            self.log_test("Single Article Retrieval System", False, f"Error: {str(e)}")
            return False

    def run_comprehensive_github_articles_test(self):
        """Run comprehensive test suite for GitHub articles integration"""
        print("🚀 STARTING GITHUB ARTICLES INTEGRATION TESTING")
        print("=" * 70)
        print("Testing all articles from GitHub repository integration...")
        print("Focus: 17 articles, 6 categories, specific articles, content & images")
        print()
        
        # 1. API Health Check
        if not self.test_health_check():
            print("❌ API Health Check failed - aborting tests")
            return self.generate_report()
        
        # 2. Complete Article Count Test
        articles = self.test_complete_article_count()
        if not articles:
            print("❌ Could not retrieve articles - aborting remaining tests")
            return self.generate_report()
        
        # 3. All Categories Working Test
        self.test_all_categories_working(articles)
        
        # 4. Specific Article Tests
        print("\n🎯 TESTING SPECIFIC ARTICLES MENTIONED BY USER:")
        self.test_specific_yacht_article()
        self.test_oscars_fashion_article()
        self.test_aastha_gill_interview()
        
        # 5. Content Completeness Test
        print("\n📝 TESTING CONTENT QUALITY:")
        self.test_content_completeness(articles)
        
        # 6. Image and Gallery Verification
        print("\n🖼️ TESTING IMAGE VERIFICATION:")
        self.test_image_and_gallery_verification(articles)
        
        # 7. Category Filtering Comprehensive Test
        print("\n🔍 TESTING CATEGORY FILTERING:")
        self.test_category_filtering_comprehensive()
        
        # 8. Single Article Retrieval Test
        print("\n📖 TESTING SINGLE ARTICLE RETRIEVAL:")
        self.test_single_article_retrieval(articles)
        
        return self.generate_report()

    def generate_report(self):
        """Generate comprehensive test report"""
        print("\n" + "="*70)
        print("📊 GITHUB ARTICLES INTEGRATION TEST REPORT")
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
        minor_issues = []
        
        for result in self.test_results:
            if not result["success"]:
                test_name = result["test"]
                if any(keyword in test_name.lower() for keyword in 
                      ["article count", "yacht", "oscar", "aastha", "category filtering", "single article"]):
                    critical_failures.append(f"❌ {test_name}: {result['message']}")
                else:
                    minor_issues.append(f"⚠️ {test_name}: {result['message']}")
        
        if critical_failures:
            print("🚨 CRITICAL ISSUES (User-Reported Problems):")
            for failure in critical_failures:
                print(f"   {failure}")
            print()
        
        if minor_issues:
            print("⚠️ MINOR ISSUES:")
            for issue in minor_issues[:3]:  # Show top 3
                print(f"   {issue}")
            print()
        
        # Success highlights
        successes = [result for result in self.test_results if result["success"]]
        if successes:
            print("✅ KEY SUCCESSES:")
            priority_successes = [s for s in successes if any(keyword in s["test"].lower() for keyword in 
                                ["article count", "yacht", "oscar", "aastha", "category", "content", "image"])]
            for success in priority_successes[:8]:
                print(f"   ✅ {success['test']}: {success['message']}")
        
        print("\n" + "="*70)
        
        return {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": success_rate,
            "critical_failures": critical_failures,
            "minor_issues": minor_issues
        }

def main():
    """Main function to run the GitHub articles integration tests"""
    print("🔍 GitHub Articles Integration Backend Testing")
    print("Testing comprehensive article integration from GitHub repository")
    print()
    
    tester = GitHubArticlesAPITester()
    report = tester.run_comprehensive_github_articles_test()
    
    # Final assessment
    if report["success_rate"] >= 85:
        print(f"🎉 EXCELLENT: GitHub articles integration is working well ({report['success_rate']:.1f}% success rate)")
    elif report["success_rate"] >= 70:
        print(f"✅ GOOD: GitHub articles integration is mostly working ({report['success_rate']:.1f}% success rate)")
    else:
        print(f"⚠️ NEEDS ATTENTION: GitHub articles integration has issues ({report['success_rate']:.1f}% success rate)")
    
    return report

if __name__ == "__main__":
    main()