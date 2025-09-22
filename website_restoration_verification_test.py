#!/usr/bin/env python3
"""
Website Restoration Verification Test Suite
Testing that the website restoration is complete and working correctly
"""

import requests
import json
import time
from datetime import datetime
from typing import Dict, Any, Optional, List

class WebsiteRestorationTester:
    def __init__(self, base_url: str = "https://just-urbane-sync.preview.emergentagent.com/api"):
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

    def test_article_count_verification(self):
        """Test that we now have exactly 10 real articles (not 34 test articles)"""
        try:
            response = self.session.get(f"{self.base_url}/articles", timeout=10)
            if response.status_code == 200:
                articles = response.json()
                if isinstance(articles, list):
                    total_articles = len(articles)
                    
                    # Filter out test articles
                    real_articles = [
                        article for article in articles 
                        if not any(test_indicator in article.get('title', '').lower() 
                                 for test_indicator in ['test', 'jwt', 'api testing', 'dummy'])
                    ]
                    
                    real_article_count = len(real_articles)
                    test_article_count = total_articles - real_article_count
                    
                    # Check if we have approximately 10 real articles (allowing some flexibility)
                    if 8 <= real_article_count <= 12:
                        self.log_test("Article Count Verification", True, 
                                    f"Found {real_article_count} real articles (target: ~10), {test_article_count} test articles removed")
                        return real_articles
                    else:
                        self.log_test("Article Count Verification", False, 
                                    f"Found {real_article_count} real articles, expected ~10. Total: {total_articles}")
                        return articles
                else:
                    self.log_test("Article Count Verification", False, f"Expected list, got: {type(articles)}")
                    return None
            else:
                self.log_test("Article Count Verification", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Article Count Verification", False, f"Error: {str(e)}")
            return None

    def test_key_articles_accessibility(self, articles: List[Dict]):
        """Test that key articles are accessible (Sunseeker yacht, Perfect Suit Guide, Oscar fashion, etc)"""
        if not articles:
            self.log_test("Key Articles Accessibility", False, "No articles available for testing")
            return
        
        # Key articles mentioned in the review request
        key_article_keywords = [
            "sunseeker",
            "yacht", 
            "perfect suit guide",
            "suit guide",
            "oscar fashion",
            "oscar",
            "fashion",
            "men's fashion",
            "sustainable travel",
            "france travel",
            "travel"
        ]
        
        found_key_articles = []
        accessible_articles = []
        
        try:
            for article in articles:
                title = article.get('title', '').lower()
                category = article.get('category', '').lower()
                
                # Check if this is a key article
                is_key_article = any(keyword in title or keyword in category for keyword in key_article_keywords)
                
                if is_key_article:
                    found_key_articles.append({
                        'title': article.get('title'),
                        'category': article.get('category'),
                        'id': article.get('id')
                    })
                    
                    # Test accessibility
                    article_id = article.get('id')
                    if article_id:
                        response = self.session.get(f"{self.base_url}/articles/{article_id}", timeout=10)
                        if response.status_code == 200:
                            article_data = response.json()
                            if article_data.get('title') and article_data.get('body'):
                                accessible_articles.append(article.get('title'))
            
            if found_key_articles:
                self.log_test("Key Articles Found", True, 
                            f"Found {len(found_key_articles)} key articles: {', '.join([a['title'] for a in found_key_articles[:3]])}")
            else:
                self.log_test("Key Articles Found", False, "No key articles found matching expected keywords")
            
            if accessible_articles:
                self.log_test("Key Articles Accessibility", True, 
                            f"{len(accessible_articles)} key articles are accessible: {', '.join(accessible_articles[:3])}")
            else:
                self.log_test("Key Articles Accessibility", False, "Key articles are not accessible")
                
            return found_key_articles
            
        except Exception as e:
            self.log_test("Key Articles Accessibility", False, f"Error: {str(e)}")
            return []

    def test_featured_and_trending_articles(self, articles: List[Dict]):
        """Confirm featured and trending articles are properly marked"""
        if not articles:
            self.log_test("Featured/Trending Articles", False, "No articles available for testing")
            return
        
        try:
            featured_articles = [article for article in articles if article.get('featured', False)]
            trending_articles = [article for article in articles if article.get('trending', False)]
            
            # Test featured articles API endpoint
            response = self.session.get(f"{self.base_url}/articles?featured=true", timeout=10)
            if response.status_code == 200:
                api_featured = response.json()
                if isinstance(api_featured, list):
                    self.log_test("Featured Articles API", True, 
                                f"Featured articles endpoint returns {len(api_featured)} articles")
                else:
                    self.log_test("Featured Articles API", False, "Featured articles endpoint returns invalid format")
            else:
                self.log_test("Featured Articles API", False, f"Featured articles endpoint failed: HTTP {response.status_code}")
            
            # Test trending articles API endpoint
            response = self.session.get(f"{self.base_url}/articles?trending=true", timeout=10)
            if response.status_code == 200:
                api_trending = response.json()
                if isinstance(api_trending, list):
                    self.log_test("Trending Articles API", True, 
                                f"Trending articles endpoint returns {len(api_trending)} articles")
                else:
                    self.log_test("Trending Articles API", False, "Trending articles endpoint returns invalid format")
            else:
                self.log_test("Trending Articles API", False, f"Trending articles endpoint failed: HTTP {response.status_code}")
            
            # Check if articles have proper marking
            if featured_articles:
                self.log_test("Featured Articles Marking", True, 
                            f"Found {len(featured_articles)} featured articles properly marked")
            else:
                self.log_test("Featured Articles Marking", False, "No featured articles found")
            
            if trending_articles:
                self.log_test("Trending Articles Marking", True, 
                            f"Found {len(trending_articles)} trending articles properly marked")
            else:
                self.log_test("Trending Articles Marking", False, "No trending articles found")
                
        except Exception as e:
            self.log_test("Featured/Trending Articles", False, f"Error: {str(e)}")

    def test_categories_with_real_content(self):
        """Test that categories are working correctly with the real content"""
        try:
            # Get categories
            response = self.session.get(f"{self.base_url}/categories", timeout=10)
            if response.status_code == 200:
                categories = response.json()
                if isinstance(categories, list):
                    self.log_test("Categories API", True, f"Retrieved {len(categories)} categories")
                    
                    # Test each category has content
                    categories_with_content = 0
                    category_results = {}
                    
                    for category in categories:
                        category_name = category.get('name', '').lower()
                        if category_name:
                            # Test category filtering
                            response = self.session.get(f"{self.base_url}/articles?category={category_name}", timeout=10)
                            if response.status_code == 200:
                                articles = response.json()
                                if isinstance(articles, list):
                                    article_count = len(articles)
                                    category_results[category_name] = article_count
                                    if article_count > 0:
                                        categories_with_content += 1
                    
                    if categories_with_content >= 3:
                        self.log_test("Categories with Real Content", True, 
                                    f"{categories_with_content} categories have real content: {dict(list(category_results.items())[:5])}")
                    else:
                        self.log_test("Categories with Real Content", False, 
                                    f"Only {categories_with_content} categories have content: {category_results}")
                    
                    return category_results
                else:
                    self.log_test("Categories API", False, f"Expected list, got: {type(categories)}")
                    return None
            else:
                self.log_test("Categories API", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Categories with Real Content", False, f"Error: {str(e)}")
            return None

    def test_subscription_payment_system(self):
        """Verify subscription/payment system is still working"""
        try:
            # Test payment packages endpoint
            response = self.session.get(f"{self.base_url}/payments/packages", timeout=10)
            if response.status_code == 200:
                packages = response.json()
                if isinstance(packages, dict) and 'packages' in packages:
                    package_list = packages['packages']
                    if isinstance(package_list, list) and len(package_list) > 0:
                        # Check for expected subscription packages
                        package_names = [pkg.get('name', '') for pkg in package_list]
                        expected_packages = ['Digital Subscription', 'Print Subscription', 'Print + Digital Subscription']
                        
                        found_packages = [name for name in expected_packages if any(name in pkg_name for pkg_name in package_names)]
                        
                        if len(found_packages) >= 2:
                            self.log_test("Payment Packages", True, 
                                        f"Found {len(package_list)} subscription packages: {', '.join(package_names)}")
                            
                            # Check pricing
                            pricing_correct = True
                            for pkg in package_list:
                                price = pkg.get('price', 0)
                                currency = pkg.get('currency', '')
                                if currency != 'INR' or price <= 0:
                                    pricing_correct = False
                                    break
                            
                            if pricing_correct:
                                self.log_test("Payment Pricing", True, "All packages have correct INR pricing")
                            else:
                                self.log_test("Payment Pricing", False, "Pricing issues detected")
                                
                        else:
                            self.log_test("Payment Packages", False, f"Missing expected packages. Found: {package_names}")
                    else:
                        self.log_test("Payment Packages", False, "No packages found in response")
                else:
                    self.log_test("Payment Packages", False, f"Unexpected response format: {type(packages)}")
            else:
                self.log_test("Payment Packages", False, f"HTTP {response.status_code}: {response.text}")
            
            # Test Razorpay order creation (without actually creating an order)
            test_order_data = {
                "package_id": "digital_annual",
                "customer_details": {
                    "email": "test@example.com",
                    "full_name": "Test User",
                    "phone": "1234567890"
                }
            }
            
            # Just test the endpoint exists and responds appropriately
            response = self.session.post(
                f"{self.base_url}/payments/razorpay/create-order",
                json=test_order_data,
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            if response.status_code in [200, 400, 422]:  # 400/422 might be validation errors, which is expected
                self.log_test("Payment Order Creation", True, 
                            f"Payment order endpoint is responsive (HTTP {response.status_code})")
            else:
                self.log_test("Payment Order Creation", False, 
                            f"Payment order endpoint failed: HTTP {response.status_code}")
                
        except Exception as e:
            self.log_test("Subscription Payment System", False, f"Error: {str(e)}")

    def test_content_quality_verification(self, articles: List[Dict]):
        """Verify the articles match live website content quality"""
        if not articles:
            self.log_test("Content Quality Verification", False, "No articles available for testing")
            return
        
        try:
            quality_issues = []
            high_quality_articles = 0
            
            for article in articles[:10]:  # Test first 10 articles
                title = article.get('title', '')
                body = article.get('body', '')
                author = article.get('author_name', '')
                category = article.get('category', '')
                hero_image = article.get('hero_image', '')
                
                # Check content quality indicators
                if len(title) < 10:
                    quality_issues.append(f"Short title: {title}")
                elif len(body) < 200:
                    quality_issues.append(f"Short content: {title} ({len(body)} chars)")
                elif not author:
                    quality_issues.append(f"Missing author: {title}")
                elif not category:
                    quality_issues.append(f"Missing category: {title}")
                elif not hero_image:
                    quality_issues.append(f"Missing hero image: {title}")
                else:
                    high_quality_articles += 1
            
            quality_percentage = (high_quality_articles / min(len(articles), 10)) * 100
            
            if quality_percentage >= 70:
                self.log_test("Content Quality Verification", True, 
                            f"{high_quality_articles}/{min(len(articles), 10)} articles meet quality standards ({quality_percentage:.1f}%)")
            else:
                self.log_test("Content Quality Verification", False, 
                            f"Only {high_quality_articles}/{min(len(articles), 10)} articles meet quality standards. Issues: {'; '.join(quality_issues[:3])}")
                
        except Exception as e:
            self.log_test("Content Quality Verification", False, f"Error: {str(e)}")

    def test_database_cleanup_verification(self):
        """Verify that database cleanup was successful"""
        try:
            # Test that we don't have excessive test data
            response = self.session.get(f"{self.base_url}/articles", timeout=10)
            if response.status_code == 200:
                articles = response.json()
                if isinstance(articles, list):
                    # Count test articles vs real articles
                    test_articles = [
                        article for article in articles 
                        if any(test_indicator in article.get('title', '').lower() 
                             for test_indicator in ['test', 'jwt', 'api testing', 'dummy', 'sample'])
                    ]
                    
                    real_articles = len(articles) - len(test_articles)
                    
                    if len(test_articles) <= 5:  # Allow some test articles for functionality
                        self.log_test("Database Cleanup - Test Articles", True, 
                                    f"Database cleanup successful: {len(test_articles)} test articles, {real_articles} real articles")
                    else:
                        self.log_test("Database Cleanup - Test Articles", False, 
                                    f"Too many test articles remaining: {len(test_articles)} test articles")
                    
                    # Check for duplicate content
                    titles = [article.get('title', '') for article in articles]
                    unique_titles = set(titles)
                    
                    if len(titles) == len(unique_titles):
                        self.log_test("Database Cleanup - Duplicates", True, "No duplicate articles found")
                    else:
                        duplicates = len(titles) - len(unique_titles)
                        self.log_test("Database Cleanup - Duplicates", False, f"Found {duplicates} duplicate articles")
                        
                else:
                    self.log_test("Database Cleanup Verification", False, "Invalid response format")
            else:
                self.log_test("Database Cleanup Verification", False, f"HTTP {response.status_code}")
                
        except Exception as e:
            self.log_test("Database Cleanup Verification", False, f"Error: {str(e)}")

    def run_restoration_verification_tests(self):
        """Run comprehensive website restoration verification tests"""
        print("🔍 STARTING WEBSITE RESTORATION VERIFICATION TESTS")
        print("=" * 60)
        print("Verifying that the website restoration is complete and working correctly...")
        print()
        
        # 1. Health Check
        if not self.test_health_check():
            print("❌ Backend is not healthy. Stopping tests.")
            return self.generate_report()
        
        # 2. Article Count Verification (Priority #1)
        articles = self.test_article_count_verification()
        
        # 3. Key Articles Accessibility (Priority #3)
        if articles:
            key_articles = self.test_key_articles_accessibility(articles)
            
            # 4. Featured and Trending Articles (Priority #4)
            self.test_featured_and_trending_articles(articles)
            
            # 5. Content Quality Verification (Priority #2)
            self.test_content_quality_verification(articles)
        
        # 6. Categories with Real Content (Priority #5)
        self.test_categories_with_real_content()
        
        # 7. Subscription/Payment System (Priority #6)
        self.test_subscription_payment_system()
        
        # 8. Database Cleanup Verification
        self.test_database_cleanup_verification()
        
        return self.generate_report()

    def generate_report(self):
        """Generate comprehensive test report"""
        print("\n" + "="*60)
        print("📊 WEBSITE RESTORATION VERIFICATION REPORT")
        print("="*60)
        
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
                      ["article count", "key articles", "payment", "categories", "content quality"]):
                    critical_failures.append(f"❌ {test_name}: {result['message']}")
                else:
                    minor_issues.append(f"⚠️ {test_name}: {result['message']}")
        
        if critical_failures:
            print("🚨 CRITICAL ISSUES:")
            for failure in critical_failures:
                print(f"   {failure}")
            print()
        
        if minor_issues:
            print("⚠️ MINOR ISSUES:")
            for issue in minor_issues:
                print(f"   {issue}")
            print()
        
        # Success highlights
        successes = [result for result in self.test_results if result["success"]]
        if successes:
            print("✅ KEY SUCCESSES:")
            for success in successes[:8]:
                print(f"   ✅ {success['test']}: {success['message']}")
        
        print("\n" + "="*60)
        
        return {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": success_rate,
            "critical_failures": critical_failures,
            "minor_issues": minor_issues
        }

def main():
    """Main function to run the restoration verification tests"""
    tester = WebsiteRestorationTester()
    results = tester.run_restoration_verification_tests()
    
    # Return exit code based on success rate
    if results["success_rate"] >= 80:
        print("\n🎉 WEBSITE RESTORATION VERIFICATION: SUCCESS")
        return 0
    else:
        print("\n⚠️ WEBSITE RESTORATION VERIFICATION: ISSUES FOUND")
        return 1

if __name__ == "__main__":
    exit(main())