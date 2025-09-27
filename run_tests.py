#!/usr/bin/env python3
"""
Test Runner for Hostel Finder MVP
Choose which test suite to run
"""
import sys
import subprocess
import requests

def check_server():
    """Check if server is running"""
    try:
        response = requests.get("http://localhost:8000/health")
        return response.status_code == 200
    except:
        return False

def run_test(script_name):
    """Run a test script"""
    print(f"🚀 Running {script_name}...")
    print("=" * 60)
    
    try:
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=False, text=True)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running {script_name}: {e}")
        return False

def main():
    print("🧪 Hostel Finder MVP Test Suite Runner")
    print("=" * 50)
    
    # Check if server is running
    if not check_server():
        print("❌ Server not running!")
        print("Please start the application first:")
        print("   python run.py")
        return
    
    print("✅ Server is running")
    
    # Available test scripts
    tests = {
        "1": ("test_all_endpoints.py", "Comprehensive Test Suite - Tests all endpoints with full scenarios"),
        "2": ("test_specific_endpoints.py", "Focused Endpoint Tests - Quick testing of individual endpoints"),
        "3": ("test_payloads.py", "Payload Testing - Test specific endpoints with various payloads"),
        "4": ("test_swagger_auth.py", "Swagger Authentication Test - Verify Swagger auth setup"),
        "5": ("test_hostel_creation.py", "Hostel Creation Test - Test hostel creation functionality")
    }
    
    print("\nAvailable test suites:")
    for key, (script, description) in tests.items():
        print(f"  {key}. {script}")
        print(f"     {description}")
    
    print("\nOptions:")
    print("  'all' - Run all test suites")
    print("  'quick' - Run quick tests (2, 3, 4)")
    print("  'comprehensive' - Run comprehensive test (1)")
    print("  'q' or 'quit' - Exit")
    
    while True:
        choice = input("\nEnter your choice (1-5, all, quick, comprehensive, q): ").strip().lower()
        
        if choice == 'q' or choice == 'quit':
            print("👋 Goodbye!")
            break
        elif choice == 'all':
            print("\n🚀 Running all test suites...")
            for key, (script, _) in tests.items():
                if key != "1":  # Skip comprehensive as it's included in all
                    run_test(script)
            run_test(tests["1"][0])  # Run comprehensive last
            break
        elif choice == 'quick':
            print("\n🚀 Running quick tests...")
            run_test(tests["2"][0])
            run_test(tests["3"][0])
            run_test(tests["4"][0])
            break
        elif choice == 'comprehensive':
            print("\n🚀 Running comprehensive test...")
            run_test(tests["1"][0])
            break
        elif choice in tests:
            script = tests[choice][0]
            run_test(script)
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
