#!/usr/bin/env python3
"""
Quick Payload Testing Script
Test specific endpoints with various payloads
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_payload(endpoint, method, payload, headers=None, expected_status=200, use_form_data=False):
    """Test a single endpoint with payload"""
    url = f"{BASE_URL}{endpoint}"
    
    print(f"\n🧪 Testing {method} {endpoint}")
    print(f"Payload: {json.dumps(payload, indent=2)}")
    
    try:
        if method.upper() == "GET":
            response = requests.get(url, headers=headers)
        elif method.upper() == "POST":
            if use_form_data:
                response = requests.post(url, data=payload, headers=headers)
            else:
                response = requests.post(url, json=payload, headers=headers)
        elif method.upper() == "PUT":
            response = requests.put(url, json=payload, headers=headers)
        elif method.upper() == "DELETE":
            response = requests.delete(url, headers=headers)
        
        print(f"Status: {response.status_code}")
        if response.status_code == expected_status:
            print("✅ SUCCESS")
            if response.content:
                try:
                    result = response.json()
                    print(f"Response: {json.dumps(result, indent=2)}")
                except:
                    print(f"Response: {response.text}")
        else:
            print("❌ FAILED")
            if response.content:
                try:
                    error = response.json()
                    print(f"Error: {json.dumps(error, indent=2)}")
                except:
                    print(f"Error: {response.text}")
    
    except Exception as e:
        print(f"❌ EXCEPTION: {str(e)}")

def get_auth_token(email, password):
    """Get authentication token"""
    response = requests.post(f"{BASE_URL}/api/v1/auth/login", data={
        "username": email,
        "password": password
    })
    
    if response.status_code == 200:
        return response.json()["access_token"]
    return None

def main():
    print("🚀 Quick Payload Testing")
    print("=" * 50)
    
    # Get tokens
    print("\n🔐 Getting authentication tokens...")
    admin_token = get_auth_token("admin@hostelfinder.com", "admin123")
    owner_token = get_auth_token("owner@hostelfinder.com", "owner123")
    student_token = get_auth_token("student@hostelfinder.com", "student123")
    
    admin_headers = {"Authorization": f"Bearer {admin_token}"} if admin_token else {}
    owner_headers = {"Authorization": f"Bearer {owner_token}"} if owner_token else {}
    student_headers = {"Authorization": f"Bearer {student_token}"} if student_token else {}
    
    # Test 1: User Registration
    print("\n" + "="*50)
    print("📝 TESTING USER REGISTRATION")
    print("="*50)
    
    test_payload("/api/v1/auth/register", "POST", {
        "name": "Payload Test User",
        "email": "payloadtest@example.com",
        "password": "testpass123",
        "gender": "male",
        "phone": "+1234567890",
        "role": "student"
    })
    
    # Test 2: User Profile
    print("\n" + "="*50)
    print("👤 TESTING USER PROFILE")
    print("="*50)
    
    test_payload("/api/v1/users/me", "GET", {}, admin_headers)
    test_payload("/api/v1/users/me", "GET", {}, owner_headers)
    test_payload("/api/v1/users/me", "GET", {}, student_headers)
    
    # Test 3: Update Profile
    print("\n" + "="*50)
    print("✏️ TESTING PROFILE UPDATE")
    print("="*50)
    
    test_payload("/api/v1/users/me", "PUT", {
        "name": "Updated Name",
        "phone": "+9876543210"
    }, student_headers)
    
    # Test 4: Hostel Creation
    print("\n" + "="*50)
    print("🏨 TESTING HOSTEL CREATION")
    print("="*50)
    
    # Owner creates hostel
    test_payload("/api/v1/hostels/", "POST", {
        "name": "Owner's Payload Hostel",
        "address": "123 Owner Street, Test City",
        "description": "A hostel created by owner via payload test",
        "video_url": "https://example.com/owner-video.mp4"
    }, owner_headers)
    
    # Admin creates hostel for specific owner
    test_payload("/api/v1/hostels/", "POST", {
        "name": "Admin's Payload Hostel",
        "address": "456 Admin Street, Test City",
        "description": "A hostel created by admin via payload test",
        "video_url": "https://example.com/admin-video.mp4",
        "owner_id": 2  # Assuming owner has ID 2
    }, admin_headers)
    
    # Test 5: Room Creation
    print("\n" + "="*50)
    print("🛏️ TESTING ROOM CREATION")
    print("="*50)
    
    # Assuming hostel ID 1 exists
    test_payload("/api/v1/hostels/1/rooms", "POST", {
        "capacity": 4,
        "beds_available": 3,
        "rent": 6000,
        "facilities": "WiFi, AC, Study Table, Wardrobe, Fan, Geyser"
    }, owner_headers)
    
    test_payload("/api/v1/hostels/1/rooms", "POST", {
        "capacity": 2,
        "beds_available": 2,
        "rent": 8000,
        "facilities": "WiFi, AC, Private Bathroom, Study Table"
    }, admin_headers)
    
    # Test 6: Review Creation
    print("\n" + "="*50)
    print("⭐ TESTING REVIEW CREATION")
    print("="*50)
    
    test_payload("/api/v1/hostels/1/reviews", "POST", {
        "rating": 5,
        "comment": "Excellent hostel! Great facilities, clean rooms, and friendly staff. Highly recommended for students!"
    }, student_headers)
    
    test_payload("/api/v1/hostels/1/reviews", "POST", {
        "rating": 4,
        "comment": "Good hostel with decent facilities. Room was clean and comfortable."
    }, student_headers)
    
    # Test 7: Error Cases
    print("\n" + "="*50)
    print("❌ TESTING ERROR CASES")
    print("="*50)
    
    # Invalid login
    test_payload("/api/v1/auth/login", "POST", {
        "username": "invalid@example.com",
        "password": "wrongpassword"
    }, expected_status=401, use_form_data=True)
    
    # Unauthorized access
    test_payload("/api/v1/users/me", "GET", {}, expected_status=401)
    
    # Student trying to create hostel
    test_payload("/api/v1/hostels/", "POST", {
        "name": "Unauthorized Hostel",
        "address": "123 Unauthorized St",
        "description": "This should fail"
    }, student_headers, expected_status=403)
    
    # Invalid data
    test_payload("/api/v1/auth/register", "POST", {
        "name": "",  # Empty name
        "email": "invalid-email",  # Invalid email
        "password": "123",  # Short password
        "gender": "invalid",  # Invalid gender
        "role": "invalid"  # Invalid role
    }, expected_status=422)
    
    print("\n🎯 Payload testing completed!")

if __name__ == "__main__":
    main()
