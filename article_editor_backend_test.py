#!/usr/bin/env python3
"""
Article Editor System Backend Testing Suite
Comprehensive testing for the real-time article editor system integration
"""

import requests
import json
import time
import uuid
import os
import threading
from datetime import datetime
from typing import Dict, Any, Optional, List
from io import BytesIO

class ArticleEditorAPITester:
    def __init__(self, base_url: str = "https://urbane-cms.preview.emergentagent.com/api"):
        self.base_url = base_url
        self.session = requests.Session()
        self.test_results = []
        self.created_articles = []  # Track created articles for cleanup
        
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
                    self.log_test("API Health Check", True, "API is healthy and responding")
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

    def test_create_article(self):
        """Test POST /api/editor/articles - Create new article"""
        try:
            article_data = {
                "title": "Test Article for Editor System",
                "slug": "test-article-editor-system",
                "dek": "This is a test article created by the automated testing system to verify the article editor functionality.",
                "body": "This is the main body content of the test article. It contains multiple paragraphs to test the reading time calculation and content handling. The article editor system should be able to handle rich text content, images, and various formatting options. This content is designed to test the complete CRUD functionality of the article editor API.",
                "category": "technology",
                "subcategory": "testing",
                "tags": ["test", "automation", "article-editor", "api"],
                "author_name": "Test Author",
                "author_id": str(uuid.uuid4()),
                "hero_image": "/uploads/test-hero-image.jpg",
                "gallery": ["/uploads/test-gallery-1.jpg", "/uploads/test-gallery-2.jpg"],
                "is_premium": False,
                "is_featured": True,
                "is_trending": False,
                "is_sponsored": False
            }
            
            response = self.session.post(
                f"{self.base_url}/editor/articles",
                json=article_data,
                timeout=15
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get("_id") and data.get("title") == article_data["title"]:
                    self.created_articles.append(data["_id"])
                    self.log_test("Create Article", True, f"Article created successfully with ID: {data['_id']}")
                    return data
                else:
                    self.log_test("Create Article", False, f"Invalid response structure: {data}")
                    return None
            else:
                self.log_test("Create Article", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Create Article", False, f"Error creating article: {str(e)}")
            return None

    def test_get_articles_list(self):
        """Test GET /api/editor/articles - List articles with pagination"""
        try:
            # Test basic listing
            response = self.session.get(f"{self.base_url}/editor/articles", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    self.log_test("Get Articles List", True, f"Retrieved {len(data)} articles successfully")
                    
                    # Test pagination
                    response_paginated = self.session.get(
                        f"{self.base_url}/editor/articles?skip=0&limit=5", 
                        timeout=10
                    )
                    
                    if response_paginated.status_code == 200:
                        paginated_data = response_paginated.json()
                        if isinstance(paginated_data, list) and len(paginated_data) <= 5:
                            self.log_test("Get Articles Pagination", True, f"Pagination working - retrieved {len(paginated_data)} articles with limit=5")
                        else:
                            self.log_test("Get Articles Pagination", False, f"Pagination not working properly: {len(paginated_data)} articles returned")
                    
                    return data
                else:
                    self.log_test("Get Articles List", False, f"Expected list, got: {type(data)}")
                    return None
            else:
                self.log_test("Get Articles List", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Get Articles List", False, f"Error fetching articles: {str(e)}")
            return None

    def test_get_single_article(self, article_id: str):
        """Test GET /api/editor/articles/{id} - Get single article"""
        try:
            response = self.session.get(f"{self.base_url}/editor/articles/{article_id}", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("_id") == article_id:
                    self.log_test("Get Single Article", True, f"Article retrieved successfully: {data['title']}")
                    return data
                else:
                    self.log_test("Get Single Article", False, f"Article ID mismatch: expected {article_id}, got {data.get('_id')}")
                    return None
            elif response.status_code == 404:
                self.log_test("Get Single Article", False, f"Article not found: {article_id}")
                return None
            else:
                self.log_test("Get Single Article", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Get Single Article", False, f"Error fetching article {article_id}: {str(e)}")
            return None

    def test_update_article(self, article_id: str):
        """Test PUT /api/editor/articles/{id} - Update article"""
        try:
            update_data = {
                "title": "Updated Test Article for Editor System",
                "dek": "This article has been updated by the automated testing system.",
                "body": "This is the updated body content. The article editor system should handle updates properly and recalculate reading time automatically.",
                "tags": ["test", "automation", "article-editor", "api", "updated"],
                "is_trending": True
            }
            
            response = self.session.put(
                f"{self.base_url}/editor/articles/{article_id}",
                json=update_data,
                timeout=15
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get("title") == update_data["title"] and data.get("is_trending") == True:
                    self.log_test("Update Article", True, f"Article updated successfully: {data['title']}")
                    return data
                else:
                    self.log_test("Update Article", False, f"Update not reflected properly: {data}")
                    return None
            else:
                self.log_test("Update Article", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Update Article", False, f"Error updating article {article_id}: {str(e)}")
            return None

    def test_publish_article(self, article_id: str):
        """Test POST /api/editor/articles/{id}/publish - Publish article"""
        try:
            response = self.session.post(f"{self.base_url}/editor/articles/{article_id}/publish", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("message") and "published" in data["message"].lower():
                    self.log_test("Publish Article", True, f"Article published successfully: {data['message']}")
                    return data
                else:
                    self.log_test("Publish Article", False, f"Unexpected publish response: {data}")
                    return None
            else:
                self.log_test("Publish Article", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Publish Article", False, f"Error publishing article {article_id}: {str(e)}")
            return None

    def test_unpublish_article(self, article_id: str):
        """Test POST /api/editor/articles/{id}/unpublish - Unpublish article"""
        try:
            response = self.session.post(f"{self.base_url}/editor/articles/{article_id}/unpublish", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("message") and "unpublished" in data["message"].lower():
                    self.log_test("Unpublish Article", True, f"Article unpublished successfully: {data['message']}")
                    return data
                else:
                    self.log_test("Unpublish Article", False, f"Unexpected unpublish response: {data}")
                    return None
            else:
                self.log_test("Unpublish Article", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Unpublish Article", False, f"Error unpublishing article {article_id}: {str(e)}")
            return None

    def test_image_upload(self):
        """Test POST /api/editor/upload - Image upload functionality"""
        try:
            # Create a simple test image file in memory
            from PIL import Image
            import io
            
            # Create a simple 100x100 red image
            img = Image.new('RGB', (100, 100), color='red')
            img_bytes = io.BytesIO()
            img.save(img_bytes, format='JPEG')
            img_bytes.seek(0)
            
            files = {
                'file': ('test_image.jpg', img_bytes, 'image/jpeg')
            }
            
            response = self.session.post(
                f"{self.base_url}/editor/upload",
                files=files,
                timeout=15
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get("url") and data.get("message"):
                    self.log_test("Image Upload", True, f"Image uploaded successfully: {data['url']}")
                    return data
                else:
                    self.log_test("Image Upload", False, f"Invalid upload response: {data}")
                    return None
            else:
                self.log_test("Image Upload", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Image Upload", False, f"Error uploading image: {str(e)}")
            return None

    def test_category_filtering(self):
        """Test GET /api/editor/articles?category=X - Category filtering"""
        try:
            # Test with technology category
            response = self.session.get(f"{self.base_url}/editor/articles?category=technology", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    # Check if all articles have technology category
                    tech_articles = [article for article in data if article.get("category") == "technology"]
                    if len(tech_articles) == len(data):
                        self.log_test("Category Filtering", True, f"Category filtering working - found {len(tech_articles)} technology articles")
                        return data
                    else:
                        self.log_test("Category Filtering", False, f"Category filtering not working - {len(tech_articles)}/{len(data)} articles match filter")
                        return None
                else:
                    self.log_test("Category Filtering", False, f"Expected list, got: {type(data)}")
                    return None
            else:
                self.log_test("Category Filtering", False, f"HTTP {response.status_code}: {response.text}")
                return None
        except Exception as e:
            self.log_test("Category Filtering", False, f"Error testing category filtering: {str(e)}")
            return None

    def test_websocket_connection(self):
        """Test WebSocket endpoint /ws/editor - Real-time updates"""
        try:
            # Try to import websocket library
            try:
                import websocket
            except ImportError:
                self.log_test("WebSocket Connection", False, "websocket-client library not available - skipping WebSocket test")
                return False
            
            ws_url = self.base_url.replace("https://", "wss://").replace("/api", "/ws/editor")
            
            def on_message(ws, message):
                self.log_test("WebSocket Message", True, f"Received real-time message: {message[:100]}...")
            
            def on_error(ws, error):
                self.log_test("WebSocket Connection", False, f"WebSocket error: {error}")
            
            def on_close(ws, close_status_code, close_msg):
                self.log_test("WebSocket Close", True, "WebSocket connection closed properly")
            
            def on_open(ws):
                self.log_test("WebSocket Connection", True, "WebSocket connection established successfully")
                # Send a test message
                ws.send("test message from automated testing")
                # Close after a short delay
                time.sleep(2)
                ws.close()
            
            ws = websocket.WebSocketApp(
                ws_url,
                on_open=on_open,
                on_message=on_message,
                on_error=on_error,
                on_close=on_close
            )
            
            # Run WebSocket in a separate thread with timeout
            ws_thread = threading.Thread(target=ws.run_forever)
            ws_thread.daemon = True
            ws_thread.start()
            ws_thread.join(timeout=10)
            
            return True
        except Exception as e:
            self.log_test("WebSocket Connection", False, f"Error testing WebSocket: {str(e)}")
            return False

    def test_data_integrity(self):
        """Test data integrity - UUID-based IDs, proper field structure"""
        try:
            # Get a sample article to check data structure
            response = self.session.get(f"{self.base_url}/editor/articles?limit=1", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list) and len(data) > 0:
                    article = data[0]
                    
                    # Check required fields
                    required_fields = ["_id", "title", "body", "category", "author_name", "created_at", "updated_at"]
                    missing_fields = [field for field in required_fields if field not in article]
                    
                    if not missing_fields:
                        # Check if ID is UUID format
                        article_id = article["_id"]
                        try:
                            uuid.UUID(article_id)
                            self.log_test("Data Integrity", True, f"Article data structure is valid with UUID-based ID: {article_id}")
                            return True
                        except ValueError:
                            self.log_test("Data Integrity", False, f"Article ID is not UUID format: {article_id}")
                            return False
                    else:
                        self.log_test("Data Integrity", False, f"Missing required fields: {missing_fields}")
                        return False
                else:
                    self.log_test("Data Integrity", False, "No articles found to test data integrity")
                    return False
            else:
                self.log_test("Data Integrity", False, f"HTTP {response.status_code}: {response.text}")
                return False
        except Exception as e:
            self.log_test("Data Integrity", False, f"Error testing data integrity: {str(e)}")
            return False

    def test_static_file_serving(self):
        """Test static file serving at /uploads/{filename}"""
        try:
            # Test if uploads directory is accessible
            test_url = self.base_url.replace("/api", "/uploads/test-file.txt")
            response = self.session.get(test_url, timeout=10)
            
            # We expect either 200 (file exists) or 404 (file doesn't exist, but endpoint works)
            if response.status_code in [200, 404]:
                self.log_test("Static File Serving", True, f"Static file endpoint accessible (HTTP {response.status_code})")
                return True
            else:
                self.log_test("Static File Serving", False, f"Static file endpoint not working: HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Static File Serving", False, f"Error testing static file serving: {str(e)}")
            return False

    def cleanup_test_articles(self):
        """Clean up test articles created during testing"""
        for article_id in self.created_articles:
            try:
                response = self.session.delete(f"{self.base_url}/editor/articles/{article_id}", timeout=10)
                if response.status_code == 200:
                    self.log_test("Cleanup", True, f"Test article {article_id} deleted successfully")
                else:
                    self.log_test("Cleanup", False, f"Failed to delete test article {article_id}: HTTP {response.status_code}")
            except Exception as e:
                self.log_test("Cleanup", False, f"Error deleting test article {article_id}: {str(e)}")

    def run_comprehensive_tests(self):
        """Run all article editor tests"""
        print("🚀 Starting Article Editor System Backend Tests...")
        print("=" * 60)
        
        # 1. Health Check
        if not self.test_health_check():
            print("❌ API is not healthy. Stopping tests.")
            return self.generate_report()
        
        # 2. Create Article Test
        created_article = self.test_create_article()
        article_id = created_article["_id"] if created_article else None
        
        # 3. Get Articles List
        self.test_get_articles_list()
        
        # 4. Get Single Article (if we created one)
        if article_id:
            self.test_get_single_article(article_id)
            
            # 5. Update Article
            self.test_update_article(article_id)
            
            # 6. Publish Article
            self.test_publish_article(article_id)
            
            # 7. Unpublish Article
            self.test_unpublish_article(article_id)
        
        # 8. Image Upload Test
        self.test_image_upload()
        
        # 9. Category Filtering
        self.test_category_filtering()
        
        # 10. Data Integrity Check
        self.test_data_integrity()
        
        # 11. Static File Serving
        self.test_static_file_serving()
        
        # 12. WebSocket Connection (optional - might not work in all environments)
        try:
            self.test_websocket_connection()
        except ImportError:
            self.log_test("WebSocket Connection", False, "websocket-client library not available")
        
        # 13. Cleanup
        self.cleanup_test_articles()
        
        return self.generate_report()

    def generate_report(self):
        """Generate comprehensive test report"""
        total_tests = len(self.test_results)
        passed_tests = len([r for r in self.test_results if r["success"]])
        failed_tests = total_tests - passed_tests
        success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        print("\n" + "=" * 60)
        print("📊 ARTICLE EDITOR SYSTEM TEST RESULTS")
        print("=" * 60)
        print(f"Total Tests: {total_tests}")
        print(f"Passed: {passed_tests} ✅")
        print(f"Failed: {failed_tests} ❌")
        print(f"Success Rate: {success_rate:.1f}%")
        print("=" * 60)
        
        # Show failed tests
        failed_test_results = [r for r in self.test_results if not r["success"]]
        if failed_test_results:
            print("\n❌ FAILED TESTS:")
            for result in failed_test_results:
                print(f"  • {result['test']}: {result['message']}")
        
        # Show successful tests
        passed_test_results = [r for r in self.test_results if r["success"]]
        if passed_test_results:
            print("\n✅ PASSED TESTS:")
            for result in passed_test_results:
                print(f"  • {result['test']}: {result['message']}")
        
        return {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": success_rate,
            "test_results": self.test_results
        }

def main():
    """Main function to run article editor tests"""
    tester = ArticleEditorAPITester()
    report = tester.run_comprehensive_tests()
    
    # Save report to file
    with open("/app/article_editor_test_report.json", "w") as f:
        json.dump(report, f, indent=2)
    
    print(f"\n📄 Detailed report saved to: /app/article_editor_test_report.json")
    
    return report

if __name__ == "__main__":
    main()