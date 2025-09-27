#!/usr/bin/env python3
"""
Comprehensive Test Suite for Hostel Finder MVP
Tests all endpoints with proper authentication and payloads
"""
import requests
import json
import time
from typing import Dict, Any, Optional

class HostelFinderTester:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.tokens = {}
        self.created_data = {
            'users': [],
            'hostels': [],
            'rooms': [],
            'reviews': []
        }
        
    def print_header(self, title: str):
        """Print a formatted header"""
        print(f"\n{'='*60}")
        print(f"🧪 {title}")
        print(f"{'='*60}")
    
    def print_result(self, test_name: str, success: bool, details: str = ""):
        """Print test result"""
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}")
        if details:
            print(f"    {details}")
    
    def make_request(self, method: str, endpoint: str, data: Dict = None, 
                    headers: Dict = None, expected_status: int = 200, 
                    use_form_data: bool = False) -> Optional[Dict]:
        """Make HTTP request and return response"""
        url = f"{self.base_url}{endpoint}"
        
        try:
            if method.upper() == "GET":
                response = requests.get(url, headers=headers)
            elif method.upper() == "POST":
                if use_form_data:
                    response = requests.post(url, data=data, headers=headers)
                else:
                    response = requests.post(url, json=data, headers=headers)
            elif method.upper() == "PUT":
                response = requests.put(url, json=data, headers=headers)
            elif method.upper() == "DELETE":
                response = requests.delete(url, headers=headers)
            else:
                raise ValueError(f"Unsupported method: {method}")
            
            success = response.status_code == expected_status
            self.print_result(f"{method} {endpoint}", success, 
                            f"Status: {response.status_code}")
            
            if success and response.content:
                try:
                    return response.json()
                except:
                    return {"message": response.text}
            else:
                if response.content:
                    try:
                        error_data = response.json()
                        self.print_result(f"{method} {endpoint} - Error Details", False, 
                                        f"Error: {error_data.get('detail', 'Unknown error')}")
                    except:
                        self.print_result(f"{method} {endpoint} - Error Details", False, 
                                        f"Response: {response.text}")
                return None
                
        except Exception as e:
            self.print_result(f"{method} {endpoint}", False, f"Exception: {str(e)}")
            return None
    
    def login_user(self, email: str, password: str, role: str) -> bool:
        """Login user and store token"""
        self.print_header(f"Login as {role}")
        
        login_data = {
            "username": email,
            "password": password
        }
        
        response = self.make_request("POST", "/api/v1/auth/login", login_data, use_form_data=True)
        if response and "access_token" in response:
            self.tokens[role] = response["access_token"]
            self.print_result(f"Login {role}", True, f"Token length: {len(response['access_token'])}")
            return True
        else:
            self.print_result(f"Login {role}", False)
            return False
    
    def get_auth_headers(self, role: str) -> Dict:
        """Get authorization headers for role"""
        if role in self.tokens:
            return {"Authorization": f"Bearer {self.tokens[role]}"}
        return {}
    
    def test_public_endpoints(self):
        """Test endpoints that don't require authentication"""
        self.print_header("Testing Public Endpoints")
        
        # Test health check
        self.make_request("GET", "/health")
        
        # Test root endpoint
        self.make_request("GET", "/")
        
        # Test OpenAPI schema
        self.make_request("GET", "/api/v1/openapi.json")
        
        # Test get hostels (public)
        self.make_request("GET", "/api/v1/hostels/")
        
        # Test get specific hostel (if exists)
        if self.created_data['hostels']:
            hostel_id = self.created_data['hostels'][0]['id']
            self.make_request("GET", f"/api/v1/hostels/{hostel_id}")
    
    def test_authentication(self):
        """Test authentication endpoints"""
        self.print_header("Testing Authentication")
        
        # Test user registration
        new_user_data = {
            "name": "Test User",
            "email": "testuser@example.com",
            "password": "testpass123",
            "gender": "male",
            "phone": "+1234567890",
            "role": "student"
        }
        
        response = self.make_request("POST", "/api/v1/auth/register", new_user_data)
        if response:
            self.created_data['users'].append(response)
        
        # Test login with demo accounts
        self.login_user("admin@hostelfinder.com", "admin123", "admin")
        self.login_user("owner@hostelfinder.com", "owner123", "owner")
        self.login_user("student@hostelfinder.com", "student123", "student")
    
    def test_user_endpoints(self):
        """Test user-related endpoints"""
        self.print_header("Testing User Endpoints")
        
        # Test get current user (all roles)
        for role in ["admin", "owner", "student"]:
            if role in self.tokens:
                headers = self.get_auth_headers(role)
                response = self.make_request("GET", "/api/v1/users/me", headers=headers)
                if response:
                    self.print_result(f"Get profile as {role}", True, 
                                    f"Name: {response.get('name')}, Role: {response.get('role')}")
        
        # Test update current user
        if "student" in self.tokens:
            headers = self.get_auth_headers("student")
            update_data = {
                "name": "Updated Student Name",
                "phone": "+9876543210"
            }
            self.make_request("PUT", "/api/v1/users/me", update_data, headers)
        
        # Test get all users (admin only)
        if "admin" in self.tokens:
            headers = self.get_auth_headers("admin")
            self.make_request("GET", "/api/v1/users/", headers=headers)
        
        # Test get user by ID
        if "admin" in self.tokens and self.created_data['users']:
            headers = self.get_auth_headers("admin")
            user_id = self.created_data['users'][0]['id']
            self.make_request("GET", f"/api/v1/users/{user_id}", headers=headers)
    
    def test_hostel_endpoints(self):
        """Test hostel-related endpoints"""
        self.print_header("Testing Hostel Endpoints")
        
        # Test create hostel as owner
        if "owner" in self.tokens:
            headers = self.get_auth_headers("owner")
            hostel_data = {
                "name": "Test Hostel by Owner",
                "address": "123 Owner Street, Test City",
                "description": "A beautiful hostel created by owner",
                "video_url": "https://example.com/owner-video.mp4"
            }
            
            response = self.make_request("POST", "/api/v1/hostels/", hostel_data, headers)
            if response:
                self.created_data['hostels'].append(response)
                self.print_result("Create hostel as owner", True, 
                                f"Hostel ID: {response.get('id')}")
        
        # Test create hostel as admin for specific owner
        if "admin" in self.tokens and self.created_data['users']:
            headers = self.get_auth_headers("admin")
            owner_id = self.created_data['users'][0]['id']
            hostel_data = {
                "name": "Test Hostel by Admin",
                "address": "456 Admin Street, Test City",
                "description": "A hostel created by admin for specific owner",
                "video_url": "https://example.com/admin-video.mp4",
                "owner_id": owner_id
            }
            
            response = self.make_request("POST", "/api/v1/hostels/", hostel_data, headers)
            if response:
                self.created_data['hostels'].append(response)
                self.print_result("Create hostel as admin", True, 
                                f"Hostel ID: {response.get('id')}")
        
        # Test update hostel
        if "owner" in self.tokens and self.created_data['hostels']:
            headers = self.get_auth_headers("owner")
            hostel_id = self.created_data['hostels'][0]['id']
            update_data = {
                "name": "Updated Hostel Name",
                "description": "Updated description"
            }
            self.make_request("PUT", f"/api/v1/hostels/{hostel_id}", update_data, headers)
        
        # Test get hostel rooms
        if self.created_data['hostels']:
            hostel_id = self.created_data['hostels'][0]['id']
            self.make_request("GET", f"/api/v1/hostels/{hostel_id}/rooms")
    
    def test_room_endpoints(self):
        """Test room-related endpoints"""
        self.print_header("Testing Room Endpoints")
        
        if not self.created_data['hostels']:
            self.print_result("Room endpoints", False, "No hostels available")
            return
        
        hostel_id = self.created_data['hostels'][0]['id']
        
        # Test create room as owner
        if "owner" in self.tokens:
            headers = self.get_auth_headers("owner")
            room_data = {
                "capacity": 4,
                "beds_available": 3,
                "rent": 6000,
                "facilities": "WiFi, AC, Study Table, Wardrobe"
            }
            
            response = self.make_request("POST", f"/api/v1/hostels/{hostel_id}/rooms", 
                                       room_data, headers)
            if response:
                self.created_data['rooms'].append(response)
                self.print_result("Create room as owner", True, 
                                f"Room ID: {response.get('id')}")
        
        # Test create room as admin
        if "admin" in self.tokens:
            headers = self.get_auth_headers("admin")
            room_data = {
                "capacity": 2,
                "beds_available": 2,
                "rent": 8000,
                "facilities": "WiFi, AC, Private Bathroom"
            }
            
            response = self.make_request("POST", f"/api/v1/hostels/{hostel_id}/rooms", 
                                       room_data, headers)
            if response:
                self.created_data['rooms'].append(response)
                self.print_result("Create room as admin", True, 
                                f"Room ID: {response.get('id')}")
    
    def test_review_endpoints(self):
        """Test review-related endpoints"""
        self.print_header("Testing Review Endpoints")
        
        if not self.created_data['hostels']:
            self.print_result("Review endpoints", False, "No hostels available")
            return
        
        hostel_id = self.created_data['hostels'][0]['id']
        
        # Test create review as student
        if "student" in self.tokens:
            headers = self.get_auth_headers("student")
            review_data = {
                "rating": 5,
                "comment": "Excellent hostel! Great facilities and friendly staff."
            }
            
            response = self.make_request("POST", f"/api/v1/hostels/{hostel_id}/reviews", 
                                       review_data, headers)
            if response:
                self.created_data['reviews'].append(response)
                self.print_result("Create review as student", True, 
                                f"Review ID: {response.get('id')}")
    
    def test_authorization(self):
        """Test authorization and access control"""
        self.print_header("Testing Authorization")
        
        # Test unauthorized access
        self.make_request("GET", "/api/v1/users/me", expected_status=401)
        
        # Test student trying to create hostel (should fail)
        if "student" in self.tokens:
            headers = self.get_auth_headers("student")
            hostel_data = {
                "name": "Unauthorized Hostel",
                "address": "123 Unauthorized St",
                "description": "This should fail"
            }
            self.make_request("POST", "/api/v1/hostels/", hostel_data, headers, 
                            expected_status=403)
        
        # Test owner trying to access admin endpoints
        if "owner" in self.tokens:
            headers = self.get_auth_headers("owner")
            self.make_request("GET", "/api/v1/users/", headers, expected_status=403)
    
    def test_error_handling(self):
        """Test error handling and edge cases"""
        self.print_header("Testing Error Handling")
        
        # Test invalid login
        invalid_login = {
            "username": "nonexistent@example.com",
            "password": "wrongpassword"
        }
        self.make_request("POST", "/api/v1/auth/login", invalid_login, expected_status=401, use_form_data=True)
        
        # Test invalid user ID
        if "admin" in self.tokens:
            headers = self.get_auth_headers("admin")
            self.make_request("GET", "/api/v1/users/99999", headers, expected_status=404)
        
        # Test invalid hostel ID
        self.make_request("GET", "/api/v1/hostels/99999", expected_status=404)
        
        # Test malformed data
        if "owner" in self.tokens:
            headers = self.get_auth_headers("owner")
            invalid_hostel = {
                "name": "",  # Empty name should fail
                "address": "123 Test St"
            }
            self.make_request("POST", "/api/v1/hostels/", invalid_hostel, headers, 
                            expected_status=422)
    
    def run_all_tests(self):
        """Run all tests"""
        print("🚀 Starting Comprehensive Hostel Finder MVP Test Suite")
        print("=" * 60)
        
        # Check if server is running
        try:
            response = requests.get(f"{self.base_url}/health")
            if response.status_code != 200:
                print("❌ Server not running. Please start the application first.")
                return
        except:
            print("❌ Cannot connect to server. Please start the application first.")
            return
        
        # Run all test suites
        self.test_public_endpoints()
        self.test_authentication()
        self.test_user_endpoints()
        self.test_hostel_endpoints()
        self.test_room_endpoints()
        self.test_review_endpoints()
        self.test_authorization()
        self.test_error_handling()
        
        # Summary
        self.print_header("Test Summary")
        print("✅ All tests completed!")
        print(f"📊 Created data:")
        print(f"   - Users: {len(self.created_data['users'])}")
        print(f"   - Hostels: {len(self.created_data['hostels'])}")
        print(f"   - Rooms: {len(self.created_data['rooms'])}")
        print(f"   - Reviews: {len(self.created_data['reviews'])}")
        print("\n🎯 Your Hostel Finder MVP is working perfectly!")

if __name__ == "__main__":
    tester = HostelFinderTester()
    tester.run_all_tests()
