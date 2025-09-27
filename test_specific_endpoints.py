#!/usr/bin/env python3
"""
Focused Test Script for Specific Endpoints
Quick testing of individual endpoints with detailed payloads
"""
import requests
import json

class EndpointTester:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
        self.tokens = {}
    
    def login(self, email, password, role):
        """Login and store token"""
        print(f"\n🔐 Logging in as {role}...")
        response = requests.post(f"{self.base_url}/api/v1/auth/login", data={
            "username": email,
            "password": password
        })
        
        if response.status_code == 200:
            token = response.json()["access_token"]
            self.tokens[role] = token
            print(f"✅ {role} login successful")
            return token
        else:
            print(f"❌ {role} login failed: {response.status_code}")
            return None
    
    def get_headers(self, role):
        """Get auth headers for role"""
        if role in self.tokens:
            return {"Authorization": f"Bearer {self.tokens[role]}"}
        return {}
    
    def test_auth_endpoints(self):
        """Test authentication endpoints"""
        print("\n" + "="*50)
        print("🔐 TESTING AUTHENTICATION ENDPOINTS")
        print("="*50)
        
        # Test registration
        print("\n📝 Testing user registration...")
        user_data = {
            "name": "Test User",
            "email": "newuser@test.com",
            "password": "testpass123",
            "gender": "female",
            "phone": "+1234567890",
            "role": "student"
        }
        
        response = requests.post(f"{self.base_url}/api/v1/auth/register", json=user_data)
        print(f"Registration: {response.status_code} - {response.json() if response.status_code == 200 else 'User might already exist'}")
        
        # Test login
        self.login("admin@hostelfinder.com", "admin123", "admin")
        self.login("owner@hostelfinder.com", "owner123", "owner")
        self.login("student@hostelfinder.com", "student123", "student")
    
    def test_user_endpoints(self):
        """Test user management endpoints"""
        print("\n" + "="*50)
        print("👤 TESTING USER ENDPOINTS")
        print("="*50)
        
        # Test get current user
        for role in ["admin", "owner", "student"]:
            if role in self.tokens:
                print(f"\n👤 Testing get profile as {role}...")
                response = requests.get(f"{self.base_url}/api/v1/users/me", 
                                      headers=self.get_headers(role))
                print(f"Status: {response.status_code}")
                if response.status_code == 200:
                    user_data = response.json()
                    print(f"User: {user_data['name']} ({user_data['role']})")
        
        # Test update profile
        if "student" in self.tokens:
            print(f"\n✏️ Testing update profile as student...")
            update_data = {
                "name": "Updated Student Name",
                "phone": "+9876543210"
            }
            response = requests.put(f"{self.base_url}/api/v1/users/me", 
                                  json=update_data, headers=self.get_headers("student"))
            print(f"Update profile: {response.status_code}")
        
        # Test admin get all users
        if "admin" in self.tokens:
            print(f"\n👥 Testing get all users as admin...")
            response = requests.get(f"{self.base_url}/api/v1/users/", 
                                  headers=self.get_headers("admin"))
            print(f"Get all users: {response.status_code}")
            if response.status_code == 200:
                users = response.json()
                print(f"Found {len(users)} users")
    
    def test_hostel_endpoints(self):
        """Test hostel management endpoints"""
        print("\n" + "="*50)
        print("🏨 TESTING HOSTEL ENDPOINTS")
        print("="*50)
        
        # Test get hostels (public)
        print(f"\n🏨 Testing get hostels (public)...")
        response = requests.get(f"{self.base_url}/api/v1/hostels/")
        print(f"Get hostels: {response.status_code}")
        if response.status_code == 200:
            hostels = response.json()
            print(f"Found {len(hostels)} hostels")
            if hostels:
                print(f"First hostel: {hostels[0]['name']}")
        
        # Test create hostel as owner
        if "owner" in self.tokens:
            print(f"\n🏨 Testing create hostel as owner...")
            hostel_data = {
                "name": "Owner's Test Hostel",
                "address": "123 Owner Street, Test City",
                "description": "A beautiful hostel created by owner",
                "video_url": "https://example.com/owner-video.mp4"
            }
            response = requests.post(f"{self.base_url}/api/v1/hostels/", 
                                   json=hostel_data, headers=self.get_headers("owner"))
            print(f"Create hostel: {response.status_code}")
            if response.status_code == 200:
                hostel = response.json()
                print(f"Created hostel: {hostel['name']} (ID: {hostel['id']})")
                return hostel['id']
        
        return None
    
    def test_room_endpoints(self, hostel_id):
        """Test room management endpoints"""
        print("\n" + "="*50)
        print("🛏️ TESTING ROOM ENDPOINTS")
        print("="*50)
        
        if not hostel_id:
            print("❌ No hostel ID provided")
            return
        
        # Test get rooms
        print(f"\n🛏️ Testing get rooms for hostel {hostel_id}...")
        response = requests.get(f"{self.base_url}/api/v1/hostels/{hostel_id}/rooms")
        print(f"Get rooms: {response.status_code}")
        if response.status_code == 200:
            rooms = response.json()
            print(f"Found {len(rooms)} rooms")
        
        # Test create room as owner
        if "owner" in self.tokens:
            print(f"\n🛏️ Testing create room as owner...")
            room_data = {
                "capacity": 4,
                "beds_available": 3,
                "rent": 6000,
                "facilities": "WiFi, AC, Study Table, Wardrobe, Fan"
            }
            response = requests.post(f"{self.base_url}/api/v1/hostels/{hostel_id}/rooms", 
                                   json=room_data, headers=self.get_headers("owner"))
            print(f"Create room: {response.status_code}")
            if response.status_code == 200:
                room = response.json()
                print(f"Created room: {room['capacity']} beds, ₹{room['rent']}/month")
    
    def test_review_endpoints(self, hostel_id):
        """Test review endpoints"""
        print("\n" + "="*50)
        print("⭐ TESTING REVIEW ENDPOINTS")
        print("="*50)
        
        if not hostel_id:
            print("❌ No hostel ID provided")
            return
        
        # Test create review as student
        if "student" in self.tokens:
            print(f"\n⭐ Testing create review as student...")
            review_data = {
                "rating": 5,
                "comment": "Excellent hostel! Great facilities, clean rooms, and friendly staff. Highly recommended!"
            }
            response = requests.post(f"{self.base_url}/api/v1/hostels/{hostel_id}/reviews", 
                                   json=review_data, headers=self.get_headers("student"))
            print(f"Create review: {response.status_code}")
            if response.status_code == 200:
                review = response.json()
                print(f"Created review: {review['rating']} stars")
    
    def test_authorization(self):
        """Test authorization and access control"""
        print("\n" + "="*50)
        print("🔒 TESTING AUTHORIZATION")
        print("="*50)
        
        # Test unauthorized access
        print(f"\n🔒 Testing unauthorized access...")
        response = requests.get(f"{self.base_url}/api/v1/users/me")
        print(f"Unauthorized access: {response.status_code} (should be 401)")
        
        # Test student trying to create hostel
        if "student" in self.tokens:
            print(f"\n🔒 Testing student trying to create hostel...")
            hostel_data = {
                "name": "Unauthorized Hostel",
                "address": "123 Unauthorized St",
                "description": "This should fail"
            }
            response = requests.post(f"{self.base_url}/api/v1/hostels/", 
                                   json=hostel_data, headers=self.get_headers("student"))
            print(f"Student create hostel: {response.status_code} (should be 403)")
        
        # Test owner trying to access admin endpoints
        if "owner" in self.tokens:
            print(f"\n🔒 Testing owner trying to access admin endpoints...")
            response = requests.get(f"{self.base_url}/api/v1/users/", 
                                  headers=self.get_headers("owner"))
            print(f"Owner access admin endpoint: {response.status_code} (should be 403)")
    
    def run_focused_tests(self):
        """Run focused endpoint tests"""
        print("🚀 Starting Focused Endpoint Tests")
        print("=" * 60)
        
        # Check server
        try:
            response = requests.get(f"{self.base_url}/health")
            if response.status_code != 200:
                print("❌ Server not running. Please start the application first.")
                return
        except:
            print("❌ Cannot connect to server. Please start the application first.")
            return
        
        # Run tests
        self.test_auth_endpoints()
        self.test_user_endpoints()
        hostel_id = self.test_hostel_endpoints()
        self.test_room_endpoints(hostel_id)
        self.test_review_endpoints(hostel_id)
        self.test_authorization()
        
        print("\n🎯 Focused tests completed!")

if __name__ == "__main__":
    tester = EndpointTester()
    tester.run_focused_tests()
