#!/usr/bin/env python3
"""
Test script to verify hostel creation endpoint works correctly
"""
import requests
import json

def test_hostel_creation():
    """Test the hostel creation endpoint"""
    base_url = "http://localhost:8000"
    
    print("🏨 Testing Hostel Creation Endpoint")
    print("=" * 50)
    
    # Step 1: Login as owner to get token
    print("1. Logging in as owner...")
    login_data = {
        "username": "owner@hostelfinder.com",
        "password": "owner123"
    }
    
    try:
        response = requests.post(f"{base_url}/api/v1/auth/login", data=login_data)
        if response.status_code == 200:
            token_data = response.json()
            token = token_data.get('access_token')
            print("✅ Login successful")
        else:
            print(f"❌ Login failed: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ Login error: {e}")
        return
    
    # Step 2: Test hostel creation
    print("\n2. Testing hostel creation...")
    headers = {"Authorization": f"Bearer {token}"}
    
    hostel_data = {
        "name": "Test Hostel from API",
        "address": "123 Test Street, Test City",
        "description": "A beautiful test hostel for testing purposes",
        "video_url": "https://example.com/video.mp4"
    }
    
    try:
        response = requests.post(f"{base_url}/api/v1/hostels/", json=hostel_data, headers=headers)
        if response.status_code == 200:
            hostel = response.json()
            print("✅ Hostel creation successful!")
            print(f"   Hostel ID: {hostel.get('id')}")
            print(f"   Hostel Name: {hostel.get('name')}")
            print(f"   Owner ID: {hostel.get('owner_id')}")
        else:
            print(f"❌ Hostel creation failed: {response.status_code}")
            print(f"   Response: {response.text}")
    except Exception as e:
        print(f"❌ Hostel creation error: {e}")
    
    # Step 3: Test unauthorized access
    print("\n3. Testing unauthorized access...")
    try:
        response = requests.post(f"{base_url}/api/v1/hostels/", json=hostel_data)
        if response.status_code == 401:
            print("✅ Unauthorized access properly blocked")
        else:
            print(f"❌ Unauthorized access not blocked: {response.status_code}")
    except Exception as e:
        print(f"❌ Unauthorized test error: {e}")
    
    print("\n🎯 Test completed!")

if __name__ == "__main__":
    test_hostel_creation()
