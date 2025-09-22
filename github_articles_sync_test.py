#!/usr/bin/env python3
"""
GitHub Articles Synchronization Test Suite
Testing synchronized GitHub articles database with exactly 9 articles and proper category distribution
"""

import requests
import json
import time
from datetime import datetime
from typing import Dict, Any, Optional, List

class GitHubArticlesSyncTester:
    def __init__(self, base_url: str = "https://content-rescue.preview.emergentagent.com/api"):
        self.base_url = base_url
        self.session = requests.Session()
        self.test_results = []
        
        # Expected GitHub articles data
        self.expected_articles = {
            "yacht": "Sunseeker 65 Sport: The Ultimate Luxury Yacht Experience",
            "oscar_fashion": "All Glam at the 94th Academy Awards: Best Dressed Celebrities", 
            "aastha_gill": "The 'Buzz' Queen: An Exclusive Interview with Aastha Gill",
            "double_wristing": "The Art of Double Wristing: Why Two Watches Are Better Than One"
        }
        
        self.expected_categories = {
            "food": 2,
            "travel": 2, 
            "fashion": 2,
            "people": 1,
            "luxury": 1,
            "technology": 1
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

    def test_exact_article_count(self):
        """Test that exactly 9 articles exist (no duplicates)"""
        try:
            response = self.session.get(f"{self.base_url}/articles", timeout=10)
            if response.status_code == 200:
                articles = response.json()
                if isinstance(articles, list):
                    article_count = len(articles)
                    if article_count == 9:
                        self.log_test("Article Count Verification", True, f"✅ EXACTLY 9 articles found as expected (no duplicates)")
                        return articles
                    else:
                        self.log_test("Article Count Verification", False, f"❌ Found {article_count} articles, expected exactly 9. Possible duplicates or missing articles.")
                        return articles
                else:
                    self.log_test("Article Count Verification", False, f"Invalid response format: {type(articles)}")
                    return None
            else:
                self.log_test("Article Count Verification", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Article Count Verification", False, f"Error: {str(e)}")
            return None

    def test_category_distribution(self, articles: List[Dict]):
        """Test category distribution matches expected GitHub structure"""
        if not articles:
            self.log_test("Category Distribution", False, "No articles provided for testing")
            return False
            
        try:
            # Count articles by category
            category_counts = {}
            for article in articles:
                category = article.get("category", "").lower()
                category_counts[category] = category_counts.get(category, 0) + 1
            
            print(f"\n📊 ACTUAL CATEGORY DISTRIBUTION:")
            for category, count in sorted(category_counts.items()):
                print(f"   {category}: {count} articles")
            
            print(f"\n📋 EXPECTED CATEGORY DISTRIBUTION:")
            for category, count in self.expected_categories.items():
                print(f"   {category}: {count} articles")
            
            # Check each expected category
            distribution_correct = True
            missing_categories = []
            incorrect_counts = []
            
            for expected_category, expected_count in self.expected_categories.items():
                actual_count = category_counts.get(expected_category, 0)
                if actual_count == 0:
                    missing_categories.append(expected_category)
                    distribution_correct = False
                elif actual_count != expected_count:
                    incorrect_counts.append(f"{expected_category}: expected {expected_count}, got {actual_count}")
                    distribution_correct = False
            
            if distribution_correct:
                self.log_test("Category Distribution", True, "✅ Perfect category distribution: food(2), travel(2), fashion(2), people(1), luxury(1), technology(1)")
                return True
            else:
                error_msg = []
                if missing_categories:
                    error_msg.append(f"Missing categories: {', '.join(missing_categories)}")
                if incorrect_counts:
                    error_msg.append(f"Incorrect counts: {', '.join(incorrect_counts)}")
                
                self.log_test("Category Distribution", False, f"❌ {'; '.join(error_msg)}")
                return False
                
        except Exception as e:
            self.log_test("Category Distribution", False, f"Error: {str(e)}")
            return False

    def test_specific_key_articles(self, articles: List[Dict]):
        """Test that specific key articles from GitHub are present"""
        if not articles:
            self.log_test("Key Articles Verification", False, "No articles provided for testing")
            return False
            
        try:
            found_articles = {}
            article_titles = [article.get("title", "").lower() for article in articles]
            
            # Check for each expected key article
            for key, expected_title in self.expected_articles.items():
                found = False
                for article in articles:
                    article_title = article.get("title", "")
                    # Check for partial matches to handle slight title variations
                    if any(keyword in article_title.lower() for keyword in expected_title.lower().split()[:3]):
                        found_articles[key] = {
                            "found": True,
                            "title": article_title,
                            "id": article.get("id"),
                            "category": article.get("category")
                        }
                        found = True
                        break
                
                if not found:
                    found_articles[key] = {"found": False, "expected": expected_title}
            
            # Report findings
            found_count = sum(1 for article in found_articles.values() if article.get("found", False))
            
            print(f"\n🔍 KEY ARTICLES VERIFICATION:")
            for key, article_info in found_articles.items():
                if article_info.get("found"):
                    print(f"   ✅ {key}: '{article_info['title']}'")
                else:
                    print(f"   ❌ {key}: MISSING - Expected '{article_info['expected']}'")
            
            if found_count == len(self.expected_articles):
                self.log_test("Key Articles Verification", True, f"✅ All {found_count} key GitHub articles found: Yacht, Oscar's Fashion, Aastha Gill, Double Wristing")
                return True
            else:
                missing_articles = [key for key, info in found_articles.items() if not info.get("found")]
                self.log_test("Key Articles Verification", False, f"❌ Only {found_count}/{len(self.expected_articles)} key articles found. Missing: {', '.join(missing_articles)}")
                return False
                
        except Exception as e:
            self.log_test("Key Articles Verification", False, f"Error: {str(e)}")
            return False

    def test_content_quality_and_images(self, articles: List[Dict]):
        """Test that articles have substantial content and proper images"""
        if not articles:
            self.log_test("Content Quality", False, "No articles provided for testing")
            return False
            
        try:
            quality_issues = []
            image_issues = []
            content_stats = {
                "substantial_content": 0,
                "has_images": 0,
                "proper_structure": 0
            }
            
            for article in articles:
                title = article.get("title", "Unknown")
                body = article.get("body", "")
                hero_image = article.get("hero_image", "")
                author = article.get("author_name", "")
                category = article.get("category", "")
                
                # Check content length (substantial content)
                if len(body) >= 200:  # Minimum 200 characters for substantial content
                    content_stats["substantial_content"] += 1
                else:
                    quality_issues.append(f"'{title}': insufficient content ({len(body)} chars)")
                
                # Check image presence and format
                if hero_image:
                    if hero_image.startswith(("http://", "https://", "/")):
                        content_stats["has_images"] += 1
                    else:
                        image_issues.append(f"'{title}': invalid image URL format")
                else:
                    image_issues.append(f"'{title}': missing hero image")
                
                # Check proper structure
                if title and author and category and body:
                    content_stats["proper_structure"] += 1
                else:
                    missing_fields = []
                    if not title: missing_fields.append("title")
                    if not author: missing_fields.append("author")
                    if not category: missing_fields.append("category")
                    if not body: missing_fields.append("body")
                    quality_issues.append(f"'{title}': missing {', '.join(missing_fields)}")
            
            total_articles = len(articles)
            
            print(f"\n📊 CONTENT QUALITY ANALYSIS:")
            print(f"   Substantial Content: {content_stats['substantial_content']}/{total_articles}")
            print(f"   Has Images: {content_stats['has_images']}/{total_articles}")
            print(f"   Proper Structure: {content_stats['proper_structure']}/{total_articles}")
            
            # Determine overall quality
            quality_threshold = 0.8  # 80% of articles should meet quality standards
            content_quality_ok = content_stats["substantial_content"] >= (total_articles * quality_threshold)
            image_quality_ok = content_stats["has_images"] >= (total_articles * quality_threshold)
            structure_quality_ok = content_stats["proper_structure"] >= (total_articles * quality_threshold)
            
            if content_quality_ok and image_quality_ok and structure_quality_ok:
                self.log_test("Content Quality", True, f"✅ High quality content: {content_stats['substantial_content']}/{total_articles} substantial, {content_stats['has_images']}/{total_articles} with images")
                return True
            else:
                issues = []
                if not content_quality_ok:
                    issues.append(f"content quality ({content_stats['substantial_content']}/{total_articles})")
                if not image_quality_ok:
                    issues.append(f"image quality ({content_stats['has_images']}/{total_articles})")
                if not structure_quality_ok:
                    issues.append(f"structure quality ({content_stats['proper_structure']}/{total_articles})")
                
                self.log_test("Content Quality", False, f"❌ Quality issues in: {', '.join(issues)}")
                return False
                
        except Exception as e:
            self.log_test("Content Quality", False, f"Error: {str(e)}")
            return False

    def test_no_duplicates(self, articles: List[Dict]):
        """Test that no duplicate articles exist"""
        if not articles:
            self.log_test("Duplicate Check", False, "No articles provided for testing")
            return False
            
        try:
            # Check for duplicate titles
            titles = [article.get("title", "").strip().lower() for article in articles]
            title_counts = {}
            for title in titles:
                if title:  # Skip empty titles
                    title_counts[title] = title_counts.get(title, 0) + 1
            
            duplicates = {title: count for title, count in title_counts.items() if count > 1}
            
            # Check for duplicate IDs
            ids = [article.get("id", "") for article in articles]
            id_counts = {}
            for article_id in ids:
                if article_id:  # Skip empty IDs
                    id_counts[article_id] = id_counts.get(article_id, 0) + 1
            
            duplicate_ids = {article_id: count for article_id, count in id_counts.items() if count > 1}
            
            if not duplicates and not duplicate_ids:
                self.log_test("Duplicate Check", True, f"✅ No duplicates found - all {len(articles)} articles are unique")
                return True
            else:
                error_msg = []
                if duplicates:
                    error_msg.append(f"Duplicate titles: {list(duplicates.keys())[:3]}")
                if duplicate_ids:
                    error_msg.append(f"Duplicate IDs: {list(duplicate_ids.keys())[:3]}")
                
                self.log_test("Duplicate Check", False, f"❌ Duplicates found: {'; '.join(error_msg)}")
                return False
                
        except Exception as e:
            self.log_test("Duplicate Check", False, f"Error: {str(e)}")
            return False

    def test_api_functionality(self):
        """Test all API endpoints work correctly with synchronized data"""
        try:
            endpoints_to_test = [
                ("/articles", "Articles listing"),
                ("/categories", "Categories listing"),
                ("/articles?category=food", "Food category filter"),
                ("/articles?category=travel", "Travel category filter"),
                ("/articles?category=fashion", "Fashion category filter"),
                ("/articles?category=luxury", "Luxury category filter"),
                ("/articles?category=people", "People category filter"),
                ("/articles?category=technology", "Technology category filter")
            ]
            
            successful_endpoints = 0
            failed_endpoints = []
            
            for endpoint, description in endpoints_to_test:
                response = self.session.get(f"{self.base_url}{endpoint}", timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    if isinstance(data, list):
                        successful_endpoints += 1
                        print(f"   ✅ {description}: {len(data)} items")
                    else:
                        failed_endpoints.append(f"{description}: invalid format")
                else:
                    failed_endpoints.append(f"{description}: HTTP {response.status_code}")
            
            if successful_endpoints == len(endpoints_to_test):
                self.log_test("API Functionality", True, f"✅ All {successful_endpoints} API endpoints working correctly")
                return True
            else:
                self.log_test("API Functionality", False, f"❌ {len(failed_endpoints)} endpoints failed: {'; '.join(failed_endpoints[:3])}")
                return False
                
        except Exception as e:
            self.log_test("API Functionality", False, f"Error: {str(e)}")
            return False

    def test_individual_article_retrieval(self, articles: List[Dict]):
        """Test fetching articles by ID/slug works properly"""
        if not articles:
            self.log_test("Individual Article Retrieval", False, "No articles provided for testing")
            return False
            
        try:
            successful_retrievals = 0
            failed_retrievals = []
            
            # Test first 3 articles for individual retrieval
            test_articles = articles[:3]
            
            for article in test_articles:
                article_id = article.get("id")
                article_slug = article.get("slug")
                article_title = article.get("title", "Unknown")
                
                # Test retrieval by ID
                if article_id:
                    response = self.session.get(f"{self.base_url}/articles/{article_id}", timeout=10)
                    if response.status_code == 200:
                        retrieved_article = response.json()
                        if retrieved_article.get("id") == article_id:
                            successful_retrievals += 1
                            print(f"   ✅ Retrieved by ID: '{article_title}'")
                        else:
                            failed_retrievals.append(f"ID mismatch for '{article_title}'")
                    else:
                        failed_retrievals.append(f"Failed to retrieve '{article_title}' by ID: HTTP {response.status_code}")
                
                # Test retrieval by slug if available
                if article_slug:
                    response = self.session.get(f"{self.base_url}/articles/{article_slug}", timeout=10)
                    if response.status_code == 200:
                        retrieved_article = response.json()
                        if retrieved_article.get("slug") == article_slug:
                            print(f"   ✅ Retrieved by slug: '{article_title}'")
                        else:
                            failed_retrievals.append(f"Slug mismatch for '{article_title}'")
                    else:
                        failed_retrievals.append(f"Failed to retrieve '{article_title}' by slug: HTTP {response.status_code}")
            
            if successful_retrievals >= len(test_articles):
                self.log_test("Individual Article Retrieval", True, f"✅ Successfully retrieved {successful_retrievals} articles individually")
                return True
            else:
                self.log_test("Individual Article Retrieval", False, f"❌ Only {successful_retrievals}/{len(test_articles)} successful retrievals. Issues: {'; '.join(failed_retrievals[:3])}")
                return False
                
        except Exception as e:
            self.log_test("Individual Article Retrieval", False, f"Error: {str(e)}")
            return False

    def test_yacht_and_categories_issue_resolution(self, articles: List[Dict]):
        """Test that the specific user-reported issue is resolved: 'YACHT AND ALL CATEGORIES NOT SHOWING ARTICLES AND IMAGES'"""
        try:
            # Test 1: Yacht article specifically
            yacht_found = False
            yacht_article = None
            
            for article in articles:
                title = article.get("title", "").lower()
                if "yacht" in title or "sunseeker" in title:
                    yacht_found = True
                    yacht_article = article
                    break
            
            if yacht_found and yacht_article:
                # Check if yacht article has image
                yacht_image = yacht_article.get("hero_image", "")
                yacht_category = yacht_article.get("category", "")
                
                if yacht_image and yacht_category:
                    self.log_test("Yacht Article Resolution", True, f"✅ Yacht article found with image and category: '{yacht_article.get('title')}' in {yacht_category}")
                else:
                    missing = []
                    if not yacht_image: missing.append("image")
                    if not yacht_category: missing.append("category")
                    self.log_test("Yacht Article Resolution", False, f"❌ Yacht article missing: {', '.join(missing)}")
            else:
                self.log_test("Yacht Article Resolution", False, "❌ Yacht article not found in database")
            
            # Test 2: All categories showing articles
            categories_with_articles = {}
            categories_with_images = {}
            
            for article in articles:
                category = article.get("category", "").lower()
                hero_image = article.get("hero_image", "")
                
                if category:
                    categories_with_articles[category] = categories_with_articles.get(category, 0) + 1
                    if hero_image:
                        categories_with_images[category] = categories_with_images.get(category, 0) + 1
            
            # Check if all expected categories have articles with images
            categories_resolved = True
            category_issues = []
            
            for expected_category in self.expected_categories.keys():
                article_count = categories_with_articles.get(expected_category, 0)
                image_count = categories_with_images.get(expected_category, 0)
                
                if article_count == 0:
                    categories_resolved = False
                    category_issues.append(f"{expected_category}: no articles")
                elif image_count == 0:
                    categories_resolved = False
                    category_issues.append(f"{expected_category}: no images")
            
            if categories_resolved:
                self.log_test("Categories Issue Resolution", True, f"✅ All categories showing articles with images: {list(categories_with_articles.keys())}")
            else:
                self.log_test("Categories Issue Resolution", False, f"❌ Category issues remain: {'; '.join(category_issues)}")
            
            return yacht_found and categories_resolved
            
        except Exception as e:
            self.log_test("Yacht and Categories Issue Resolution", False, f"Error: {str(e)}")
            return False

    def run_github_sync_tests(self):
        """Run comprehensive GitHub articles synchronization tests"""
        print("🔄 STARTING GITHUB ARTICLES SYNCHRONIZATION TESTING")
        print("=" * 70)
        print("Testing synchronized GitHub articles database with exactly 9 articles...")
        print("User reported: 'YACHT AND ALL CATEGORIES NOT SHOWING ARTICLES AND IMAGES'")
        print("Expected: ALL DATA FROM GITHUB with NO DUPLICATES")
        print()
        
        # 1. Health Check
        if not self.test_health_check():
            print("❌ Backend not healthy, stopping tests")
            return self.generate_report()
        
        # 2. Article Count Verification (CRITICAL)
        articles = self.test_exact_article_count()
        if not articles:
            print("❌ Cannot proceed without articles data")
            return self.generate_report()
        
        # 3. Category Distribution (CRITICAL)
        self.test_category_distribution(articles)
        
        # 4. Specific Key Articles (CRITICAL)
        self.test_specific_key_articles(articles)
        
        # 5. Content Quality and Images (CRITICAL)
        self.test_content_quality_and_images(articles)
        
        # 6. No Duplicates Check (CRITICAL)
        self.test_no_duplicates(articles)
        
        # 7. API Functionality (CRITICAL)
        self.test_api_functionality()
        
        # 8. Individual Article Retrieval (CRITICAL)
        self.test_individual_article_retrieval(articles)
        
        # 9. Specific Issue Resolution (USER PRIORITY)
        self.test_yacht_and_categories_issue_resolution(articles)
        
        return self.generate_report()

    def generate_report(self):
        """Generate comprehensive test report"""
        print("\n" + "="*70)
        print("📊 GITHUB ARTICLES SYNCHRONIZATION TEST REPORT")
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
        user_priority_issues = []
        
        for result in self.test_results:
            if not result["success"]:
                test_name = result["test"]
                message = result["message"]
                
                if any(keyword in test_name.lower() for keyword in ["article count", "category distribution", "key articles", "duplicate", "yacht"]):
                    critical_failures.append(f"❌ {test_name}: {message}")
                else:
                    user_priority_issues.append(f"⚠️ {test_name}: {message}")
        
        if critical_failures:
            print("🚨 CRITICAL ISSUES (Must be fixed):")
            for failure in critical_failures:
                print(f"   {failure}")
            print()
        
        if user_priority_issues:
            print("⚠️ OTHER ISSUES:")
            for issue in user_priority_issues:
                print(f"   {issue}")
            print()
        
        # Success highlights
        successes = [result for result in self.test_results if result["success"]]
        if successes:
            print("✅ SUCCESSFUL TESTS:")
            for success in successes:
                print(f"   ✅ {success['test']}: {success['message']}")
        
        print("\n" + "="*70)
        
        # Final assessment
        if success_rate >= 90:
            print("🎉 GITHUB SYNCHRONIZATION: EXCELLENT - Ready for production")
        elif success_rate >= 75:
            print("⚠️ GITHUB SYNCHRONIZATION: GOOD - Minor issues to address")
        elif success_rate >= 50:
            print("🔧 GITHUB SYNCHRONIZATION: NEEDS WORK - Several issues to fix")
        else:
            print("🚨 GITHUB SYNCHRONIZATION: CRITICAL ISSUES - Major problems need immediate attention")
        
        return {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": success_rate,
            "critical_failures": critical_failures,
            "user_priority_issues": user_priority_issues
        }

def main():
    """Main test execution"""
    print("🚀 GitHub Articles Synchronization Test Suite")
    print("Testing backend with synchronized GitHub articles database")
    print()
    
    tester = GitHubArticlesSyncTester()
    results = tester.run_github_sync_tests()
    
    print(f"\n🏁 Testing completed with {results['success_rate']:.1f}% success rate")
    
    if results['critical_failures']:
        print(f"⚠️ {len(results['critical_failures'])} critical issues need immediate attention")
        return 1
    else:
        print("✅ All critical tests passed!")
        return 0

if __name__ == "__main__":
    exit(main())