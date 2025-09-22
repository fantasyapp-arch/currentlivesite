#!/usr/bin/env python3
"""
Just Urbane Magazine - Comprehensive Backend Testing Suite
Testing all requirements from the review request with focus on:
1. Article API endpoints testing
2. Database content verification (9 articles with proper categories)
3. Categories API testing (13 categories with subcategories)
4. API response format testing
5. Error handling
"""

import requests
import json
import time
from datetime import datetime
from typing import Dict, Any, Optional, List

class JustUrbaneComprehensiveTester:
    def __init__(self, base_url: str = "https://just-urbane-sync.preview.emergentagent.com/api"):
        self.base_url = base_url
        self.session = requests.Session()
        self.test_results = []
        self.critical_failures = []
        self.minor_issues = []
        
    def log_test(self, test_name: str, success: bool, message: str, response_data: Any = None, is_critical: bool = False):
        """Log test results with priority classification"""
        result = {
            "test": test_name,
            "success": success,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "response_data": response_data,
            "is_critical": is_critical
        }
        self.test_results.append(result)
        
        if not success:
            if is_critical:
                self.critical_failures.append(f"❌ {test_name}: {message}")
            else:
                self.minor_issues.append(f"⚠️ {test_name}: {message}")
        
        status = "✅ PASS" if success else "❌ FAIL"
        priority = " [CRITICAL]" if is_critical and not success else ""
        print(f"{status}{priority} {test_name}: {message}")

    def test_api_health(self):
        """Test API health and connectivity"""
        try:
            response = self.session.get(f"{self.base_url}/health", timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "healthy":
                    self.log_test("API Health Check", True, "Backend API is healthy and responding correctly")
                    return True
                else:
                    self.log_test("API Health Check", False, f"Unexpected health status: {data}", is_critical=True)
                    return False
            else:
                self.log_test("API Health Check", False, f"HTTP {response.status_code}: {response.text}", is_critical=True)
                return False
        except Exception as e:
            self.log_test("API Health Check", False, f"Connection error: {str(e)}", is_critical=True)
            return False

    def test_articles_api_endpoints(self):
        """Test Article API Endpoints - REVIEW REQUEST PRIORITY 1"""
        print("\n📰 ARTICLE API ENDPOINTS TESTING")
        print("=" * 50)
        
        # Test 1: GET /api/articles (should return array of all articles)
        try:
            response = self.session.get(f"{self.base_url}/articles", timeout=10)
            if response.status_code == 200:
                articles = response.json()
                if isinstance(articles, list):
                    article_count = len(articles)
                    self.log_test("GET /api/articles", True, f"Retrieved {article_count} articles as array", is_critical=True)
                    
                    # Verify articles have required fields
                    if articles:
                        sample_article = articles[0]
                        required_fields = ["id", "title", "body", "category", "author_name", "published_at"]
                        missing_fields = [field for field in required_fields if field not in sample_article]
                        
                        if not missing_fields:
                            self.log_test("Article Structure", True, "Articles have all required fields")
                        else:
                            self.log_test("Article Structure", False, f"Missing fields: {missing_fields}", is_critical=True)
                    
                    return articles
                else:
                    self.log_test("GET /api/articles", False, f"Expected array, got {type(articles)}", is_critical=True)
                    return None
            else:
                self.log_test("GET /api/articles", False, f"HTTP {response.status_code}: {response.text}", is_critical=True)
                return None
        except Exception as e:
            self.log_test("GET /api/articles", False, f"Error: {str(e)}", is_critical=True)
            return None

    def test_specific_article_slugs(self):
        """Test specific article slugs from review request"""
        print("\n🎯 SPECIFIC ARTICLE SLUG TESTING")
        print("=" * 40)
        
        # Test specific slugs mentioned in review request
        test_slugs = [
            "sunseeker-65-sport-luxury-yacht-review",
            "double-wristing-smartwatch-traditional-watch-trend"
        ]
        
        successful_retrievals = 0
        
        for slug in test_slugs:
            try:
                response = self.session.get(f"{self.base_url}/articles/{slug}", timeout=10)
                if response.status_code == 200:
                    article = response.json()
                    if isinstance(article, dict) and "id" in article:
                        # Verify it's returned as article object directly (not wrapped in data property)
                        if "data" not in article or article.get("title"):
                            successful_retrievals += 1
                            self.log_test(f"Article Slug - {slug}", True, f"Retrieved article: {article.get('title', 'Unknown')}")
                            
                            # Check if it has proper category assignment
                            category = article.get("category")
                            if category:
                                self.log_test(f"Category Assignment - {slug}", True, f"Article properly categorized as: {category}")
                            else:
                                self.log_test(f"Category Assignment - {slug}", False, "Article missing category assignment")
                        else:
                            self.log_test(f"Article Slug - {slug}", False, "Article wrapped in data property instead of direct object")
                    else:
                        self.log_test(f"Article Slug - {slug}", False, f"Invalid article format: {type(article)}")
                elif response.status_code == 404:
                    self.log_test(f"Article Slug - {slug}", False, f"Article not found: {slug}", is_critical=True)
                else:
                    self.log_test(f"Article Slug - {slug}", False, f"HTTP {response.status_code}: {response.text}")
            except Exception as e:
                self.log_test(f"Article Slug - {slug}", False, f"Error: {str(e)}")
        
        return successful_retrievals >= 1  # At least one should work

    def test_database_content_verification(self):
        """Test Database Content Verification - REVIEW REQUEST PRIORITY 2"""
        print("\n🗄️ DATABASE CONTENT VERIFICATION")
        print("=" * 40)
        
        try:
            # Get all articles to verify count and structure
            response = self.session.get(f"{self.base_url}/articles?limit=50", timeout=10)
            if response.status_code != 200:
                self.log_test("Database Content Setup", False, f"Failed to get articles: HTTP {response.status_code}", is_critical=True)
                return False
            
            articles = response.json()
            if not isinstance(articles, list):
                self.log_test("Database Content", False, f"Invalid articles response: {type(articles)}", is_critical=True)
                return False
            
            # Test 1: Verify 9 articles are present (as mentioned in review request)
            article_count = len(articles)
            if article_count >= 9:
                self.log_test("Article Count Verification", True, f"Database contains {article_count} articles (expected ≥9)")
            else:
                self.log_test("Article Count Verification", False, f"Only {article_count} articles found, expected ≥9", is_critical=True)
            
            # Test 2: Check proper category assignments
            expected_categories = ["fashion", "technology", "travel", "people", "food", "luxury"]
            category_distribution = {}
            articles_with_categories = 0
            
            for article in articles:
                category = article.get("category")
                if category:
                    articles_with_categories += 1
                    category_lower = category.lower()
                    category_distribution[category_lower] = category_distribution.get(category_lower, 0) + 1
            
            # Check if articles have proper category assignments
            if articles_with_categories >= article_count * 0.9:  # 90% should have categories
                self.log_test("Category Assignment Coverage", True, f"{articles_with_categories}/{article_count} articles have category assignments")
            else:
                self.log_test("Category Assignment Coverage", False, f"Only {articles_with_categories}/{article_count} articles have categories", is_critical=True)
            
            # Check for expected categories
            found_expected_categories = [cat for cat in expected_categories if cat in category_distribution]
            if len(found_expected_categories) >= 4:
                self.log_test("Expected Categories Present", True, f"Found {len(found_expected_categories)} expected categories: {found_expected_categories}")
            else:
                self.log_test("Expected Categories Present", False, f"Only {len(found_expected_categories)} expected categories found: {found_expected_categories}")
            
            # Test 3: Verify article data structure matches GitHub repository format
            github_required_fields = ["title", "body", "author_name", "category", "published_at"]
            github_optional_fields = ["dek", "author_id", "gallery", "hero_image", "tags", "slug"]
            
            articles_with_github_structure = 0
            for article in articles[:10]:  # Test first 10 articles
                has_required = all(field in article for field in github_required_fields)
                has_some_optional = any(field in article for field in github_optional_fields)
                
                if has_required and has_some_optional:
                    articles_with_github_structure += 1
            
            if articles_with_github_structure >= 8:  # 80% should match
                self.log_test("GitHub Repository Format", True, f"{articles_with_github_structure}/10 articles match GitHub repository structure")
            else:
                self.log_test("GitHub Repository Format", False, f"Only {articles_with_github_structure}/10 articles match expected structure")
            
            return {
                "article_count": article_count,
                "category_distribution": category_distribution,
                "github_structure_compliance": articles_with_github_structure >= 8
            }
            
        except Exception as e:
            self.log_test("Database Content Verification", False, f"Error: {str(e)}", is_critical=True)
            return False

    def test_categories_api(self):
        """Test Categories API - REVIEW REQUEST PRIORITY 3"""
        print("\n🏷️ CATEGORIES API TESTING")
        print("=" * 30)
        
        try:
            response = self.session.get(f"{self.base_url}/categories", timeout=10)
            if response.status_code == 200:
                categories = response.json()
                if isinstance(categories, list):
                    category_count = len(categories)
                    
                    # Test 1: Verify all 13 categories exist (as mentioned in review request)
                    if category_count >= 13:
                        self.log_test("Categories Count", True, f"Retrieved {category_count} categories (expected ≥13)")
                    else:
                        self.log_test("Categories Count", False, f"Only {category_count} categories found, expected ≥13", is_critical=True)
                    
                    # Test 2: Check for proper subcategories
                    categories_with_subcategories = 0
                    subcategory_examples = []
                    
                    for category in categories:
                        if isinstance(category, dict):
                            subcategories = category.get("subcategories", [])
                            if subcategories and len(subcategories) > 0:
                                categories_with_subcategories += 1
                                subcategory_examples.append(f"{category.get('name', 'Unknown')}: {subcategories[:3]}")
                    
                    if categories_with_subcategories >= 5:
                        self.log_test("Subcategories Structure", True, f"{categories_with_subcategories} categories have subcategories")
                        if subcategory_examples:
                            self.log_test("Subcategory Examples", True, f"Examples: {'; '.join(subcategory_examples[:3])}")
                    else:
                        self.log_test("Subcategories Structure", False, f"Only {categories_with_subcategories} categories have subcategories")
                    
                    # Test 3: Verify category data structure
                    valid_structure_count = 0
                    for category in categories:
                        if isinstance(category, dict) and "name" in category:
                            valid_structure_count += 1
                    
                    if valid_structure_count == category_count:
                        self.log_test("Categories Data Structure", True, "All categories have proper data structure")
                    else:
                        self.log_test("Categories Data Structure", False, f"Only {valid_structure_count}/{category_count} categories have valid structure")
                    
                    return categories
                else:
                    self.log_test("Categories API", False, f"Expected array, got {type(categories)}", is_critical=True)
                    return None
            else:
                self.log_test("Categories API", False, f"HTTP {response.status_code}: {response.text}", is_critical=True)
                return None
        except Exception as e:
            self.log_test("Categories API", False, f"Error: {str(e)}", is_critical=True)
            return None

    def test_api_response_formats(self):
        """Test API Response Format - REVIEW REQUEST PRIORITY 4"""
        print("\n📋 API RESPONSE FORMAT TESTING")
        print("=" * 35)
        
        try:
            # Test 1: Single article endpoints return article objects directly
            response = self.session.get(f"{self.base_url}/articles?limit=1", timeout=10)
            if response.status_code == 200:
                articles = response.json()
                if articles and isinstance(articles, list):
                    article_id = articles[0].get("id")
                    if article_id:
                        # Test single article retrieval
                        single_response = self.session.get(f"{self.base_url}/articles/{article_id}", timeout=10)
                        if single_response.status_code == 200:
                            single_article = single_response.json()
                            
                            # Verify it's returned as direct object, not wrapped in data property
                            if isinstance(single_article, dict) and "id" in single_article and "data" not in single_article:
                                self.log_test("Single Article Format", True, "Single article returned as direct object (not wrapped)")
                            else:
                                self.log_test("Single Article Format", False, "Single article improperly wrapped or formatted")
                        else:
                            self.log_test("Single Article Format", False, f"Failed to retrieve single article: HTTP {single_response.status_code}")
                    else:
                        self.log_test("Single Article Format", False, "No article ID available for testing")
            
            # Test 2: Multi-article endpoints return arrays directly
            multi_endpoints = [
                ("/articles", "Articles listing"),
                ("/categories", "Categories listing")
            ]
            
            for endpoint, description in multi_endpoints:
                response = self.session.get(f"{self.base_url}{endpoint}", timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    if isinstance(data, list):
                        self.log_test(f"Multi-item Format - {description}", True, f"{description} returns array directly")
                    elif isinstance(data, dict) and "data" in data:
                        self.log_test(f"Multi-item Format - {description}", False, f"{description} improperly wrapped in data property")
                    else:
                        self.log_test(f"Multi-item Format - {description}", False, f"{description} returns unexpected format: {type(data)}")
                else:
                    self.log_test(f"Multi-item Format - {description}", False, f"HTTP {response.status_code}")
            
            # Test 3: Check all required fields are present in responses
            response = self.session.get(f"{self.base_url}/articles?limit=5", timeout=10)
            if response.status_code == 200:
                articles = response.json()
                if articles and isinstance(articles, list):
                    required_fields = ["id", "title", "body", "category", "author_name"]
                    
                    field_coverage = {}
                    for field in required_fields:
                        field_coverage[field] = sum(1 for article in articles if field in article and article[field] is not None)
                    
                    missing_fields = [field for field, count in field_coverage.items() if count < len(articles)]
                    
                    if not missing_fields:
                        self.log_test("Required Fields Coverage", True, "All required fields present in article responses")
                    else:
                        self.log_test("Required Fields Coverage", False, f"Missing fields in some articles: {missing_fields}", is_critical=True)
            
            return True
            
        except Exception as e:
            self.log_test("API Response Format", False, f"Error: {str(e)}")
            return False

    def test_error_handling(self):
        """Test Error Handling - REVIEW REQUEST PRIORITY 5"""
        print("\n🚨 ERROR HANDLING TESTING")
        print("=" * 30)
        
        try:
            # Test 1: Non-existent article slugs return proper 404 responses
            non_existent_slugs = [
                "non-existent-article-slug-12345",
                "fake-article-that-does-not-exist",
                "invalid-slug-test"
            ]
            
            proper_404_count = 0
            for slug in non_existent_slugs:
                response = self.session.get(f"{self.base_url}/articles/{slug}", timeout=10)
                if response.status_code == 404:
                    proper_404_count += 1
                    try:
                        error_data = response.json()
                        if "detail" in error_data or "message" in error_data:
                            self.log_test(f"404 Error Format - {slug}", True, "Proper 404 response with error message")
                        else:
                            self.log_test(f"404 Error Format - {slug}", False, "404 response missing error details")
                    except:
                        self.log_test(f"404 Error Format - {slug}", True, "404 response received (non-JSON)")
                else:
                    self.log_test(f"404 Error - {slug}", False, f"Expected 404, got HTTP {response.status_code}")
            
            if proper_404_count >= 2:
                self.log_test("404 Error Handling", True, f"{proper_404_count}/{len(non_existent_slugs)} non-existent articles properly return 404")
            else:
                self.log_test("404 Error Handling", False, f"Only {proper_404_count}/{len(non_existent_slugs)} articles return proper 404")
            
            # Test 2: Invalid category requests
            invalid_categories = ["invalid-category-xyz", "non-existent-cat"]
            
            for category in invalid_categories:
                response = self.session.get(f"{self.base_url}/articles?category={category}", timeout=10)
                if response.status_code == 200:
                    articles = response.json()
                    if isinstance(articles, list) and len(articles) == 0:
                        self.log_test(f"Invalid Category - {category}", True, "Invalid category returns empty array (graceful handling)")
                    else:
                        self.log_test(f"Invalid Category - {category}", False, f"Invalid category returned {len(articles)} articles")
                else:
                    # Could be 400 or other error code, which is also acceptable
                    self.log_test(f"Invalid Category - {category}", True, f"Invalid category properly handled with HTTP {response.status_code}")
            
            # Test 3: Malformed requests
            malformed_tests = [
                (f"{self.base_url}/articles/", "Empty article ID"),
                (f"{self.base_url}/articles?limit=invalid", "Invalid limit parameter")
            ]
            
            for url, description in malformed_tests:
                response = self.session.get(url, timeout=10)
                if response.status_code in [400, 404, 422]:  # Acceptable error codes
                    self.log_test(f"Malformed Request - {description}", True, f"Properly handled with HTTP {response.status_code}")
                else:
                    self.log_test(f"Malformed Request - {description}", False, f"Unexpected response: HTTP {response.status_code}")
            
            return True
            
        except Exception as e:
            self.log_test("Error Handling", False, f"Error: {str(e)}")
            return False

    def test_article_navigation_compatibility(self):
        """Test Article Navigation Compatibility"""
        print("\n🧭 ARTICLE NAVIGATION COMPATIBILITY")
        print("=" * 40)
        
        try:
            # Get articles to test navigation
            response = self.session.get(f"{self.base_url}/articles?limit=10", timeout=10)
            if response.status_code != 200:
                self.log_test("Navigation Setup", False, f"Failed to get articles: HTTP {response.status_code}")
                return False
            
            articles = response.json()
            if not articles:
                self.log_test("Navigation Test", False, "No articles available for navigation testing")
                return False
            
            # Test navigation by different methods
            navigation_success = 0
            total_tests = 0
            
            for article in articles[:5]:  # Test first 5 articles
                article_id = article.get("id")
                article_slug = article.get("slug")
                
                # Test navigation by ID
                if article_id:
                    total_tests += 1
                    response_id = self.session.get(f"{self.base_url}/articles/{article_id}", timeout=10)
                    if response_id.status_code == 200:
                        navigation_success += 1
                
                # Test navigation by slug (if available)
                if article_slug:
                    total_tests += 1
                    response_slug = self.session.get(f"{self.base_url}/articles/{article_slug}", timeout=10)
                    if response_slug.status_code == 200:
                        navigation_success += 1
            
            if navigation_success >= total_tests * 0.8:  # 80% success rate
                self.log_test("Article Navigation", True, f"{navigation_success}/{total_tests} navigation attempts successful")
            else:
                self.log_test("Article Navigation", False, f"Only {navigation_success}/{total_tests} navigation attempts successful", is_critical=True)
            
            return navigation_success >= total_tests * 0.8
            
        except Exception as e:
            self.log_test("Article Navigation", False, f"Error: {str(e)}")
            return False

    def run_comprehensive_tests(self):
        """Run all comprehensive tests for Just Urbane application"""
        print("🏛️ JUST URBANE COMPREHENSIVE BACKEND TESTING")
        print("=" * 60)
        print("Testing all requirements from review request...")
        print()
        
        # 1. API Health Check
        health_ok = self.test_api_health()
        if not health_ok:
            print("❌ API is not healthy - stopping tests")
            return self.generate_final_report()
        
        # 2. Article API Endpoints Testing
        articles = self.test_articles_api_endpoints()
        
        # 3. Specific Article Slugs Testing
        self.test_specific_article_slugs()
        
        # 4. Database Content Verification
        self.test_database_content_verification()
        
        # 5. Categories API Testing
        self.test_categories_api()
        
        # 6. API Response Format Testing
        self.test_api_response_formats()
        
        # 7. Error Handling Testing
        self.test_error_handling()
        
        # 8. Article Navigation Compatibility
        self.test_article_navigation_compatibility()
        
        return self.generate_final_report()

    def generate_final_report(self):
        """Generate comprehensive final report"""
        print("\n" + "="*70)
        print("📊 JUST URBANE COMPREHENSIVE TEST REPORT")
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
        
        # Critical failures
        if self.critical_failures:
            print("🚨 CRITICAL ISSUES (MUST FIX):")
            for failure in self.critical_failures[:10]:
                print(f"   {failure}")
            print()
        
        # Minor issues
        if self.minor_issues:
            print("⚠️ MINOR ISSUES:")
            for issue in self.minor_issues[:5]:
                print(f"   {issue}")
            print()
        
        # Key successes
        key_successes = [r for r in self.test_results if r["success"] and any(keyword in r["test"].lower() for keyword in ["api health", "articles", "categories", "database"])]
        if key_successes:
            print("✅ KEY SUCCESSES:")
            for success in key_successes[:8]:
                print(f"   ✅ {success['test']}: {success['message']}")
            print()
        
        # Review request compliance
        print("🎯 REVIEW REQUEST COMPLIANCE:")
        compliance_items = [
            ("Article API Endpoints", any("GET /api/articles" in r["test"] for r in self.test_results if r["success"])),
            ("Specific Article Slugs", any("Article Slug" in r["test"] for r in self.test_results if r["success"])),
            ("Database Content (9+ articles)", any("Article Count" in r["test"] for r in self.test_results if r["success"])),
            ("Categories API (13+ categories)", any("Categories Count" in r["test"] for r in self.test_results if r["success"])),
            ("Response Format Compliance", any("Response Format" in r["test"] or "Single Article Format" in r["test"] for r in self.test_results if r["success"])),
            ("Error Handling (404s)", any("404 Error" in r["test"] for r in self.test_results if r["success"]))
        ]
        
        for item, status in compliance_items:
            status_icon = "✅" if status else "❌"
            print(f"   {status_icon} {item}")
        
        print("\n" + "="*70)
        
        return {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": success_rate,
            "critical_failures": len(self.critical_failures),
            "minor_issues": len(self.minor_issues),
            "review_compliance": sum(1 for _, status in compliance_items if status)
        }

def main():
    """Main testing function"""
    print("🚀 Starting Just Urbane Comprehensive Backend Testing...")
    print("Focus: Article APIs, Database Content, Categories, Response Formats, Error Handling")
    print()
    
    tester = JustUrbaneComprehensiveTester()
    results = tester.run_comprehensive_tests()
    
    print(f"\n🏁 Testing completed with {results['success_rate']:.1f}% success rate")
    if results['critical_failures'] > 0:
        print(f"⚠️ {results['critical_failures']} critical issues need immediate attention")
    
    return results

if __name__ == "__main__":
    main()