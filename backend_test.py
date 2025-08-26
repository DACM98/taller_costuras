import requests
import sys
import json
from datetime import datetime, timezone

class SewingAppAPITester:
    def __init__(self, base_url="https://stitch-tracker-3.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.created_order_id = None
        self.service_ids = []

    def run_test(self, name, method, endpoint, expected_status, data=None, params=None):
        """Run a single API test"""
        url = f"{self.api_url}/{endpoint}" if endpoint else self.api_url
        headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, params=params)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=headers, params=params)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json()
                    if isinstance(response_data, list):
                        print(f"   Response: List with {len(response_data)} items")
                    elif isinstance(response_data, dict):
                        print(f"   Response keys: {list(response_data.keys())}")
                    return True, response_data
                except:
                    return True, {}
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                try:
                    error_data = response.json()
                    print(f"   Error: {error_data}")
                except:
                    print(f"   Error: {response.text}")
                return False, {}

        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, {}

    def test_welcome_message(self):
        """Test the root endpoint"""
        success, response = self.run_test(
            "Welcome Message",
            "GET",
            "",
            200
        )
        return success

    def test_get_services(self):
        """Test getting all services"""
        success, response = self.run_test(
            "Get Services",
            "GET",
            "services",
            200
        )
        if success and isinstance(response, list):
            self.service_ids = [service['id'] for service in response]
            print(f"   Found {len(response)} services")
            if len(response) > 0:
                print(f"   Sample service: {response[0]['name']} - ${response[0]['base_price']}")
        return success

    def test_get_orders(self):
        """Test getting all orders"""
        success, response = self.run_test(
            "Get Orders",
            "GET",
            "orders",
            200
        )
        if success and isinstance(response, list):
            print(f"   Found {len(response)} orders")
        return success

    def test_get_gallery(self):
        """Test getting gallery items"""
        success, response = self.run_test(
            "Get Gallery",
            "GET",
            "gallery",
            200
        )
        if success and isinstance(response, list):
            print(f"   Found {len(response)} gallery items")
        return success

    def test_get_materials(self):
        """Test getting materials"""
        success, response = self.run_test(
            "Get Materials",
            "GET",
            "materials",
            200
        )
        if success and isinstance(response, list):
            print(f"   Found {len(response)} materials")
        return success

    def test_get_dashboard_stats(self):
        """Test getting dashboard statistics"""
        success, response = self.run_test(
            "Get Dashboard Stats",
            "GET",
            "dashboard/stats",
            200
        )
        if success:
            print(f"   Stats: {response}")
        return success

    def test_create_order(self):
        """Test creating a new order"""
        if not self.service_ids:
            print("❌ Cannot test order creation - no services available")
            return False

        order_data = {
            "client_name": "Test Cliente",
            "client_phone": "+1234567890",
            "services": [self.service_ids[0]],  # Use first available service
            "notes": "Pedido de prueba automatizada",
            "delivery_date": "2024-12-31T10:00:00Z"
        }

        success, response = self.run_test(
            "Create Order",
            "POST",
            "orders",
            200,
            data=order_data
        )
        
        if success and 'id' in response:
            self.created_order_id = response['id']
            print(f"   Created order ID: {self.created_order_id}")
            print(f"   Total amount: ${response.get('total_amount', 'N/A')}")
        return success

    def test_update_order_status(self):
        """Test updating order status"""
        if not self.created_order_id:
            print("❌ Cannot test order status update - no order created")
            return False

        success, response = self.run_test(
            "Update Order Status",
            "PUT",
            f"orders/{self.created_order_id}/status",
            200,
            params={"status": "in_progress"}
        )
        return success

    def test_get_specific_order(self):
        """Test getting a specific order"""
        if not self.created_order_id:
            print("❌ Cannot test specific order retrieval - no order created")
            return False

        success, response = self.run_test(
            "Get Specific Order",
            "GET",
            f"orders/{self.created_order_id}",
            200
        )
        if success:
            print(f"   Order status: {response.get('status', 'N/A')}")
        return success

def main():
    print("🧪 Starting Sewing App API Tests")
    print("=" * 50)
    
    tester = SewingAppAPITester()
    
    # Run all tests in sequence
    tests = [
        tester.test_welcome_message,
        tester.test_get_services,
        tester.test_get_orders,
        tester.test_get_gallery,
        tester.test_get_materials,
        tester.test_get_dashboard_stats,
        tester.test_create_order,
        tester.test_update_order_status,
        tester.test_get_specific_order,
    ]
    
    print(f"\n🚀 Running {len(tests)} API tests...")
    
    for test in tests:
        test()
    
    # Print final results
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {tester.tests_passed}/{tester.tests_run} tests passed")
    
    if tester.tests_passed == tester.tests_run:
        print("🎉 All tests passed!")
        return 0
    else:
        print(f"⚠️  {tester.tests_run - tester.tests_passed} tests failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())