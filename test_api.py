"""
API Test Script for SkillBarter
Tests all endpoints to verify functionality
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000/api"

def print_response(response, endpoint):
    print(f"\n{'='*60}")
    print(f"Testing: {endpoint}")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        if isinstance(data, list):
            print(f"Results: {len(data)} items")
            if data:
                print(f"First item: {json.dumps(data[0], indent=2)}")
        else:
            print(f"Data: {json.dumps(data, indent=2)}")
    else:
        print(f"Error: {response.text}")

def test_api():
    print("🧪 Testing SkillBarter API")
    print("="*60)
    
    # Test Profiles
    try:
        response = requests.get(f"{BASE_URL}/profiles/")
        print_response(response, "GET /api/profiles/")
    except Exception as e:
        print(f"Error testing profiles: {e}")
    
    # Test Skills
    try:
        response = requests.get(f"{BASE_URL}/skills/")
        print_response(response, "GET /api/skills/")
    except Exception as e:
        print(f"Error testing skills: {e}")
    
    # Test Listings
    try:
        response = requests.get(f"{BASE_URL}/listings/")
        print_response(response, "GET /api/listings/")
    except Exception as e:
        print(f"Error testing listings: {e}")
    
    # Test Transactions
    try:
        response = requests.get(f"{BASE_URL}/transactions/")
        print_response(response, "GET /api/transactions/")
    except Exception as e:
        print(f"Error testing transactions: {e}")
    
    # Test specific profile
    try:
        response = requests.get(f"{BASE_URL}/profiles/1/")
        print_response(response, "GET /api/profiles/1/")
    except Exception as e:
        print(f"Error testing specific profile: {e}")
    
    print("\n" + "="*60)
    print("✅ API Testing Complete!")
    print("\nAccess the following URLs in your browser:")
    print(f"  - Home: http://127.0.0.1:8000/")
    print(f"  - Admin: http://127.0.0.1:8000/admin/")
    print(f"  - API Root: http://127.0.0.1:8000/api/")
    print(f"  - Profiles: http://127.0.0.1:8000/api/profiles/")
    print(f"  - Skills: http://127.0.0.1:8000/api/skills/")
    print(f"  - Listings: http://127.0.0.1:8000/api/listings/")
    print(f"  - Transactions: http://127.0.0.1:8000/api/transactions/")

if __name__ == '__main__':
    test_api()
