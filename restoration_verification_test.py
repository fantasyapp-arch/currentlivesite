#!/usr/bin/env python3
"""
Just Urbane Magazine - Original Website Data Restoration Verification Test
Testing the restoration of original articles, image galleries, and digital magazine functionality
"""

import requests
import json
import time
from datetime import datetime
from typing import Dict, Any, Optional, List

class RestorationVerificationTester:
    def __init__(self, base_url: str = "https://content-rescue.preview.emergentagent.com/api"):
        self.base_url = base_url
        self.session = requests.Session()
        self.test_results = []
        
        # Expected original articles with their specifications
        self.expected_original_articles = {
            "atlantis-the-palm-dubai-crown-jewel-luxury": {
                "title": "Atlantis The Palm: Dubai's Crown Jewel of Luxury",
                "category": "luxury",
                "subcategory": "hotels",
                "expected_content_length": 4618,
                "expected_gallery_images": 8,
                "description": "Luxury hotel review"
            },
            "when-in-france-ultimate-destination-guide": {
                "title": "When In France: Ultimate Destination Guide",
                "category": "travel",
                "subcategory": "destinations",
                "expected_content_length": 5180,
                "expected_gallery_images": 8,
                "description": "France travel guide"
            },
            "travel-with-clear-conscious-sustainable-travel-guide": {
                "title": "Travel With A Clear Conscious: The Sustainable Travel Guide",
                "category": "travel",
                "subcategory": "guides",
                "expected_content_length": 3827,
                "expected_gallery_images": 5,
                "description": "Sustainable travel guide"
            },
            "scottish-leader-original-whiskey-complete-review": {
                "title": "Scottish Leader Original Whiskey: A Complete Review",
                "category": "food",
                "subcategory": "drinks",
                "expected_content_length": 2616,
                "expected_gallery_images": 2,
                "description": "Whiskey review"
            },
            "bit-italiano-newly-re-launched-celini": {
                "title": "A bit of Italiano at the newly re-launched Celini",
                "category": "food",
                "subcategory": "restaurant review",
                "expected_content_length": 2664,
                "expected_gallery_images": 2,
                "description": "Restaurant review"
            }
        }
        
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
        
    def test_api_health(self):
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

    def test_original_articles_restoration(self):
        """Test restoration of the 5 original articles with full content"""
        print("\n📰 TESTING ORIGINAL ARTICLES RESTORATION")
        print("=" * 60)
        
        try:
            # Get all articles
            response = self.session.get(f"{self.base_url}/articles", timeout=15)
            if response.status_code != 200:
                self.log_test("Original Articles - API Access", False, f"Failed to access articles API: HTTP {response.status_code}")
                return False
            
            articles = response.json()
            if not isinstance(articles, list):
                self.log_test("Original Articles - Response Format", False, f"Invalid response format: {type(articles)}")
                return False
            
            self.log_test("Articles API Access", True, f"Successfully retrieved {len(articles)} articles from API")
            
            # Check for each expected original article
            found_articles = {}
            articles_found = 0
            
            for article in articles:
                article_title = article.get("title", "").strip()
                article_slug = article.get("slug", "").strip()
                
                # Match by title or slug
                for expected_slug, expected_data in self.expected_original_articles.items():
                    expected_title = expected_data["title"]
                    
                    if (article_title.lower() == expected_title.lower() or 
                        article_slug == expected_slug or
                        expected_title.lower() in article_title.lower()):
                        
                        found_articles[expected_slug] = article
                        articles_found += 1
                        
                        # Test individual article details
                        self.test_individual_article_restoration(expected_slug, expected_data, article)
                        break
            
            # Summary of found articles
            if articles_found == 5:
                self.log_test("Original Articles - Complete Restoration", True, f"All 5 original articles found and restored")
            elif articles_found >= 3:
                missing = [slug for slug in self.expected_original_articles.keys() if slug not in found_articles]
                self.log_test("Original Articles - Partial Restoration", True, f"Found {articles_found}/5 original articles. Missing: {missing}")
            else:
                self.log_test("Original Articles - Restoration Failed", False, f"Only found {articles_found}/5 original articles")
            
            return found_articles
            
        except Exception as e:
            self.log_test("Original Articles Restoration", False, f"Error during restoration test: {str(e)}")
            return {}

    def test_individual_article_restoration(self, slug: str, expected_data: Dict, article: Dict):
        """Test individual article restoration details"""
        article_title = expected_data["title"]
        
        # Test 1: Content Quality Verification
        body_content = article.get("body", "")
        expected_length = expected_data["expected_content_length"]
        actual_length = len(body_content)
        
        # Allow for some variation in content length (±20%)
        length_tolerance = expected_length * 0.2
        min_length = expected_length - length_tolerance
        max_length = expected_length + length_tolerance
        
        if min_length <= actual_length <= max_length:
            self.log_test(f"Content Quality - {article_title}", True, f"Content length verified: {actual_length} chars (expected ~{expected_length})")
        elif actual_length >= min_length:
            self.log_test(f"Content Quality - {article_title}", True, f"Content length acceptable: {actual_length} chars (expected ~{expected_length})")
        else:
            self.log_test(f"Content Quality - {article_title}", False, f"Content too short: {actual_length} chars (expected ~{expected_length})")
        
        # Test 2: Category and Subcategory
        article_category = article.get("category", "").lower()
        article_subcategory = article.get("subcategory", "").lower()
        expected_category = expected_data["category"].lower()
        expected_subcategory = expected_data["subcategory"].lower()
        
        if article_category == expected_category:
            self.log_test(f"Category - {article_title}", True, f"Category correct: {article_category}")
        else:
            self.log_test(f"Category - {article_title}", False, f"Category mismatch: got '{article_category}', expected '{expected_category}'")
        
        # Test 3: Required Fields Present
        required_fields = ["id", "title", "body", "author_name", "hero_image", "published_at"]
        missing_fields = [field for field in required_fields if not article.get(field)]
        
        if not missing_fields:
            self.log_test(f"Required Fields - {article_title}", True, "All required fields present")
        else:
            self.log_test(f"Required Fields - {article_title}", False, f"Missing fields: {missing_fields}")
        
        # Test 4: Image Gallery (if available in article data)
        images = article.get("images", []) or article.get("gallery", []) or []
        hero_image = article.get("hero_image")
        
        total_images = len(images) + (1 if hero_image else 0)
        expected_images = expected_data["expected_gallery_images"]
        
        if total_images >= expected_images:
            self.log_test(f"Image Gallery - {article_title}", True, f"Image gallery complete: {total_images} images (expected {expected_images})")
        elif total_images >= expected_images * 0.7:  # Allow for 70% of expected images
            self.log_test(f"Image Gallery - {article_title}", True, f"Image gallery mostly complete: {total_images} images (expected {expected_images})")
        else:
            self.log_test(f"Image Gallery - {article_title}", False, f"Image gallery incomplete: {total_images} images (expected {expected_images})")

    def test_digital_magazine_api(self):
        """Test new digital magazine endpoints"""
        print("\n📖 TESTING DIGITAL MAGAZINE API")
        print("=" * 40)
        
        try:
            # Test 1: GET /api/magazines - Should return magazine issues
            response = self.session.get(f"{self.base_url}/magazines", timeout=10)
            if response.status_code == 200:
                magazines = response.json()
                if isinstance(magazines, list):
                    self.log_test("Digital Magazine API - Magazines List", True, f"Retrieved {len(magazines)} magazine issues")
                    
                    # Test 2: GET /api/magazines/{magazine_id} - Test with specific ID
                    if magazines:
                        # Try to find the specific magazine mentioned in review request
                        target_magazine = None
                        for mag in magazines:
                            mag_id = mag.get("id", "")
                            if "just-urbane-august-2025" in mag_id or "august-2025" in mag_id.lower():
                                target_magazine = mag
                                break
                        
                        if not target_magazine and magazines:
                            target_magazine = magazines[0]  # Use first available magazine
                        
                        if target_magazine:
                            mag_id = target_magazine.get("id")
                            response_single = self.session.get(f"{self.base_url}/magazines/{mag_id}", timeout=10)
                            if response_single.status_code == 200:
                                magazine_data = response_single.json()
                                self.log_test("Digital Magazine API - Single Magazine", True, f"Successfully retrieved magazine: {magazine_data.get('title', mag_id)}")
                                
                                # Check magazine structure
                                required_mag_fields = ["id", "title", "pages"]
                                missing_mag_fields = [field for field in required_mag_fields if field not in magazine_data]
                                if not missing_mag_fields:
                                    self.log_test("Digital Magazine - Structure", True, "Magazine has required fields (id, title, pages)")
                                else:
                                    self.log_test("Digital Magazine - Structure", False, f"Magazine missing fields: {missing_mag_fields}")
                            else:
                                self.log_test("Digital Magazine API - Single Magazine", False, f"Failed to retrieve single magazine: HTTP {response_single.status_code}")
                        else:
                            self.log_test("Digital Magazine API - Single Magazine", False, "No magazines available to test single retrieval")
                    else:
                        self.log_test("Digital Magazine API - Single Magazine", False, "No magazines available for testing")
                        
                    return magazines
                else:
                    self.log_test("Digital Magazine API - Magazines List", False, f"Invalid response format: {type(magazines)}")
                    return None
            else:
                self.log_test("Digital Magazine API - Magazines List", False, f"HTTP {response.status_code}: {response.text}")
                return None
                
        except Exception as e:
            self.log_test("Digital Magazine API", False, f"Error testing magazine API: {str(e)}")
            return None

    def test_categories_api_structure(self):
        """Test /api/categories endpoint for new category structure"""
        print("\n🏷️ TESTING CATEGORIES API STRUCTURE")
        print("=" * 40)
        
        try:
            response = self.session.get(f"{self.base_url}/categories", timeout=10)
            if response.status_code == 200:
                categories = response.json()
                if isinstance(categories, list):
                    self.log_test("Categories API - Access", True, f"Retrieved {len(categories)} categories")
                    
                    # Check for expected categories from original articles
                    expected_categories = ["luxury", "travel", "food"]
                    found_categories = []
                    
                    for category in categories:
                        cat_name = category.get("name", "").lower()
                        cat_display_name = category.get("display_name", "").lower()
                        
                        for expected in expected_categories:
                            if expected in cat_name or expected in cat_display_name:
                                found_categories.append(expected)
                                break
                    
                    if len(found_categories) >= 2:
                        self.log_test("Categories API - Original Categories", True, f"Found original categories: {found_categories}")
                    else:
                        self.log_test("Categories API - Original Categories", False, f"Missing original categories. Found: {found_categories}")
                    
                    # Check category structure
                    categories_with_subcategories = 0
                    for category in categories:
                        if "subcategories" in category or isinstance(category.get("subcategories"), list):
                            categories_with_subcategories += 1
                    
                    if categories_with_subcategories > 0:
                        self.log_test("Categories API - Subcategory Support", True, f"{categories_with_subcategories} categories have subcategory support")
                    else:
                        self.log_test("Categories API - Subcategory Support", False, "No categories have subcategory support")
                    
                    return categories
                else:
                    self.log_test("Categories API - Access", False, f"Invalid response format: {type(categories)}")
                    return None
            else:
                self.log_test("Categories API - Access", False, f"HTTP {response.status_code}: {response.text}")
                return None
                
        except Exception as e:
            self.log_test("Categories API", False, f"Error testing categories API: {str(e)}")
            return None

    def test_original_website_features(self):
        """Test original website features functionality"""
        print("\n🌐 TESTING ORIGINAL WEBSITE FEATURES")
        print("=" * 40)
        
        try:
            # Test 1: Article by slug retrieval
            test_slugs = list(self.expected_original_articles.keys())[:2]  # Test first 2 slugs
            
            slug_retrieval_success = 0
            for slug in test_slugs:
                response = self.session.get(f"{self.base_url}/articles/{slug}", timeout=10)
                if response.status_code == 200:
                    article = response.json()
                    if article.get("slug") == slug or slug in article.get("title", "").lower().replace(" ", "-"):
                        slug_retrieval_success += 1
                        self.log_test(f"Article by Slug - {slug}", True, f"Successfully retrieved article by slug")
                    else:
                        self.log_test(f"Article by Slug - {slug}", False, f"Slug mismatch in retrieved article")
                else:
                    # Try alternative slug formats
                    alt_slug = slug.replace("-", " ")
                    response_alt = self.session.get(f"{self.base_url}/articles/{alt_slug}", timeout=10)
                    if response_alt.status_code == 200:
                        slug_retrieval_success += 1
                        self.log_test(f"Article by Slug - {slug}", True, f"Retrieved article with alternative slug format")
                    else:
                        self.log_test(f"Article by Slug - {slug}", False, f"Failed to retrieve article by slug: HTTP {response.status_code}")
            
            if slug_retrieval_success >= 1:
                self.log_test("Article by Slug Retrieval", True, f"{slug_retrieval_success}/{len(test_slugs)} slug retrievals successful")
            else:
                self.log_test("Article by Slug Retrieval", False, f"No successful slug retrievals")
            
            # Test 2: Category filtering
            original_categories = ["travel", "food", "luxury"]
            category_filtering_success = 0
            
            for category in original_categories:
                response = self.session.get(f"{self.base_url}/articles?category={category}", timeout=10)
                if response.status_code == 200:
                    articles = response.json()
                    if isinstance(articles, list):
                        category_filtering_success += 1
                        self.log_test(f"Category Filtering - {category.title()}", True, f"Retrieved {len(articles)} {category} articles")
                    else:
                        self.log_test(f"Category Filtering - {category.title()}", False, f"Invalid response format")
                else:
                    self.log_test(f"Category Filtering - {category.title()}", False, f"HTTP {response.status_code}")
            
            if category_filtering_success >= 2:
                self.log_test("Category Filtering", True, f"{category_filtering_success}/{len(original_categories)} category filters working")
            else:
                self.log_test("Category Filtering", False, f"Only {category_filtering_success}/{len(original_categories)} category filters working")
            
            # Test 3: Complete article content display
            response = self.session.get(f"{self.base_url}/articles?limit=5", timeout=10)
            if response.status_code == 200:
                articles = response.json()
                if articles:
                    content_display_success = 0
                    for article in articles[:3]:  # Test first 3 articles
                        body = article.get("body", "")
                        title = article.get("title", "Unknown")
                        
                        if len(body) > 500:  # Substantial content
                            content_display_success += 1
                            self.log_test(f"Content Display - {title[:30]}...", True, f"Complete content available ({len(body)} chars)")
                        else:
                            self.log_test(f"Content Display - {title[:30]}...", False, f"Content too short ({len(body)} chars)")
                    
                    if content_display_success >= 2:
                        self.log_test("Complete Article Content Display", True, f"{content_display_success}/3 articles have complete content")
                    else:
                        self.log_test("Complete Article Content Display", False, f"Only {content_display_success}/3 articles have complete content")
                else:
                    self.log_test("Complete Article Content Display", False, "No articles available for content testing")
            else:
                self.log_test("Complete Article Content Display", False, f"Failed to retrieve articles for content testing: HTTP {response.status_code}")
            
            return True
            
        except Exception as e:
            self.log_test("Original Website Features", False, f"Error testing original features: {str(e)}")
            return False

    def test_image_gallery_functionality(self):
        """Test image gallery functionality for restored articles"""
        print("\n🖼️ TESTING IMAGE GALLERY FUNCTIONALITY")
        print("=" * 40)
        
        try:
            # Get articles and check for image galleries
            response = self.session.get(f"{self.base_url}/articles?limit=10", timeout=10)
            if response.status_code != 200:
                self.log_test("Image Gallery - Articles Access", False, f"Failed to access articles: HTTP {response.status_code}")
                return False
            
            articles = response.json()
            if not articles:
                self.log_test("Image Gallery - Articles Access", False, "No articles available for image testing")
                return False
            
            articles_with_images = 0
            articles_with_galleries = 0
            total_images_found = 0
            
            for article in articles:
                title = article.get("title", "Unknown")
                
                # Check for hero image
                hero_image = article.get("hero_image")
                if hero_image:
                    articles_with_images += 1
                    total_images_found += 1
                
                # Check for image galleries
                images = article.get("images", []) or article.get("gallery", []) or []
                if images and len(images) > 0:
                    articles_with_galleries += 1
                    total_images_found += len(images)
                    self.log_test(f"Image Gallery - {title[:30]}...", True, f"Gallery found with {len(images)} images")
                elif hero_image:
                    self.log_test(f"Image Gallery - {title[:30]}...", True, f"Hero image present")
                else:
                    self.log_test(f"Image Gallery - {title[:30]}...", False, f"No images found")
            
            # Summary
            total_articles = len(articles)
            if articles_with_images >= total_articles * 0.7:  # 70% of articles should have images
                self.log_test("Image Gallery - Overall Coverage", True, f"{articles_with_images}/{total_articles} articles have images, {total_images_found} total images")
            else:
                self.log_test("Image Gallery - Overall Coverage", False, f"Only {articles_with_images}/{total_articles} articles have images")
            
            if articles_with_galleries > 0:
                self.log_test("Image Gallery - Gallery Support", True, f"{articles_with_galleries} articles have image galleries")
            else:
                self.log_test("Image Gallery - Gallery Support", False, "No articles have image galleries")
            
            return articles_with_images >= 3
            
        except Exception as e:
            self.log_test("Image Gallery Functionality", False, f"Error testing image galleries: {str(e)}")
            return False

    def run_complete_restoration_verification(self):
        """Run complete restoration verification test suite"""
        print("🔍 STARTING ORIGINAL WEBSITE DATA RESTORATION VERIFICATION")
        print("=" * 80)
        print("Testing restoration of original articles, image galleries, and digital magazine functionality...")
        print()
        
        # 1. API Health Check
        if not self.test_api_health():
            print("❌ API Health Check failed - aborting tests")
            return self.generate_report()
        
        # 2. Original Articles Restoration
        found_articles = self.test_original_articles_restoration()
        
        # 3. Digital Magazine API
        magazines = self.test_digital_magazine_api()
        
        # 4. Categories API Structure
        categories = self.test_categories_api_structure()
        
        # 5. Original Website Features
        features_working = self.test_original_website_features()
        
        # 6. Image Gallery Functionality
        galleries_working = self.test_image_gallery_functionality()
        
        return self.generate_report()

    def generate_report(self):
        """Generate comprehensive restoration verification report"""
        print("\n" + "="*80)
        print("📊 ORIGINAL WEBSITE DATA RESTORATION VERIFICATION REPORT")
        print("="*80)
        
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
        
        # Categorize results by restoration area
        restoration_areas = {
            "Original Articles": [],
            "Content Quality": [],
            "Image Galleries": [],
            "Digital Magazine": [],
            "Categories API": [],
            "Website Features": [],
            "API Health": []
        }
        
        for result in self.test_results:
            test_name = result["test"]
            status = "✅" if result["success"] else "❌"
            message = f"{status} {test_name}: {result['message']}"
            
            if "Original Articles" in test_name or "Content Quality" in test_name:
                restoration_areas["Original Articles"].append(message)
            elif "Image Gallery" in test_name:
                restoration_areas["Image Galleries"].append(message)
            elif "Digital Magazine" in test_name:
                restoration_areas["Digital Magazine"].append(message)
            elif "Categories API" in test_name:
                restoration_areas["Categories API"].append(message)
            elif any(keyword in test_name for keyword in ["Article by Slug", "Category Filtering", "Content Display"]):
                restoration_areas["Website Features"].append(message)
            elif "API Health" in test_name:
                restoration_areas["API Health"].append(message)
            else:
                restoration_areas["Original Articles"].append(message)
        
        # Display results by area
        for area, messages in restoration_areas.items():
            if messages:
                print(f"🔍 {area.upper()}:")
                for message in messages[:5]:  # Show top 5 per area
                    print(f"   {message}")
                if len(messages) > 5:
                    print(f"   ... and {len(messages) - 5} more tests")
                print()
        
        # Critical findings
        critical_failures = [r for r in self.test_results if not r["success"] and 
                           any(keyword in r["test"] for keyword in ["Original Articles", "Digital Magazine", "API Health"])]
        
        if critical_failures:
            print("🚨 CRITICAL RESTORATION ISSUES:")
            for failure in critical_failures[:3]:
                print(f"   ❌ {failure['test']}: {failure['message']}")
            print()
        
        # Success highlights
        key_successes = [r for r in self.test_results if r["success"] and 
                        any(keyword in r["test"] for keyword in ["Complete Restoration", "Digital Magazine", "Content Quality"])]
        
        if key_successes:
            print("✅ KEY RESTORATION SUCCESSES:")
            for success in key_successes[:3]:
                print(f"   ✅ {success['test']}: {success['message']}")
            print()
        
        print("="*80)
        
        return {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": success_rate,
            "restoration_areas": restoration_areas,
            "critical_failures": critical_failures
        }

def main():
    """Main function to run restoration verification tests"""
    print("🔍 Just Urbane Magazine - Original Website Data Restoration Verification")
    print("Testing restoration of original articles, image galleries, and digital magazine functionality")
    print()
    
    tester = RestorationVerificationTester()
    results = tester.run_complete_restoration_verification()
    
    print(f"\n🏁 RESTORATION VERIFICATION COMPLETE")
    print(f"Success Rate: {results['success_rate']:.1f}% ({results['passed_tests']}/{results['total_tests']} tests passed)")
    
    if results['success_rate'] >= 80:
        print("✅ RESTORATION VERIFICATION SUCCESSFUL - Original website data appears to be properly restored")
    elif results['success_rate'] >= 60:
        print("⚠️ RESTORATION VERIFICATION PARTIAL - Some original data restored, issues need attention")
    else:
        print("❌ RESTORATION VERIFICATION FAILED - Significant issues with original data restoration")

if __name__ == "__main__":
    main()