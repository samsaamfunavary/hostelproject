#!/usr/bin/env python3
"""
Test script to verify Swagger authentication setup
"""
import requests
import json

def test_swagger_auth():
    """Test the Swagger authentication setup"""
    base_url = "http://localhost:8000"
    
    print("🔐 Testing Swagger Authentication Setup")
    print("=" * 50)
    
    # Test 1: Check if app is running
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✅ Application is running")
        else:
            print("❌ Application not responding")
            return
    except Exception as e:
        print(f"❌ Cannot connect to application: {e}")
        return
    
    # Test 2: Check OpenAPI schema
    try:
        response = requests.get(f"{base_url}/api/v1/openapi.json")
        if response.status_code == 200:
            schema = response.json()
            if "securitySchemes" in schema.get("components", {}):
                print("✅ Swagger authentication configured")
                print(f"   Security schemes: {list(schema['components']['securitySchemes'].keys())}")
            else:
                print("❌ No security schemes found")
        else:
            print("❌ Cannot access OpenAPI schema")
    except Exception as e:
        print(f"❌ Error accessing OpenAPI: {e}")
    
    # Test 3: Test login endpoint
    try:
        login_data = {
            "username": "admin@hostelfinder.com",
            "password": "admin123"
        }
        response = requests.post(f"{base_url}/api/v1/auth/login", data=login_data)
        if response.status_code == 200:
            token_data = response.json()
            print("✅ Login endpoint working")
            print(f"   Token type: {token_data.get('token_type')}")
            print(f"   Token length: {len(token_data.get('access_token', ''))}")
        else:
            print(f"❌ Login failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing login: {e}")
    
    print("\n🎯 Next Steps:")
    print("1. Open http://localhost:8000/docs in your browser")
    print("2. Click 'Authorize' button (🔒 lock icon)")
    print("3. Use the login endpoint to get a token")
    print("4. Paste the token in the authorization dialog")
    print("5. Test protected endpoints!")

if __name__ == "__main__":
    test_swagger_auth()
