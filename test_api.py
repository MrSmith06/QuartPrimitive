import requests
import json

# API endpoint
BASE_URL = "http://127.0.0.1:5333"

# API key from .env file
API_KEY = "550e8400-e29b-41d4-a716-446655440000"

def test_get_endpoint():
    """Test the GET endpoint"""
    response = requests.get(f"{BASE_URL}/test")
    print("GET /test response:")
    print(json.dumps(response.json(), indent=2))
    print()

def test_execute_function(project, function, args=None, kwargs=None):
    """Test the POST endpoint to execute a function"""
    if args is None:
        args = []
    if kwargs is None:
        kwargs = {}

    payload = {
        "api_key": API_KEY,
        "project": project,
        "function": function,
        "args": args,
        "kwargs": kwargs
    }

    response = requests.post(f"{BASE_URL}/execute", json=payload)
    print(f"POST /execute response for {function}:")
    print(f"Status code: {response.status_code}")
    try:
        print(json.dumps(response.json(), indent=2))
    except Exception:
        print(response.text)
    print()

def test_run_function(project, function, args=None, kwargs=None):
    """Test the POST endpoint to run a function asynchronously"""
    if args is None:
        args = []
    if kwargs is None:
        kwargs = {}

    payload = {
        "api_key": API_KEY,
        "project": project,
        "function": function,
        "args": args,
        "kwargs": kwargs
    }

    response = requests.post(f"{BASE_URL}/run", json=payload)
    print(f"POST /run response for {function}:")
    print(f"Status code: {response.status_code}")
    try:
        print(json.dumps(response.json(), indent=2))
    except Exception:
        print(response.text)
    print()

if __name__ == "__main__":
    # Test the GET endpoint
    test_get_endpoint()

    # Test various functions from craft_world using /execute
    test_execute_function("craft_world", "get_uuid")
    test_execute_function("craft_world", "get_timeshifted_uuid")
    test_execute_function("craft_world", "get_timestamp")

    # Test with arguments using /execute
    test_execute_function("craft_world", "shift_uuid_seq", args=["550e8400-e29b-71d4-8000-446655440000"])

    # Test various functions from craft_world using /run
    test_run_function("test_long_script", "sync_long_task", args=[1])
    test_run_function("test_long_script", "async_long_task", args=[2])

    # Test with wrong project name for /execute
    test_execute_function("craft_world2222", "get_timestamp")
    test_execute_function("craft_world", "get_timestamp22222")

    # Test with invalid API key for /execute
    payload = {
        "api_key": "invalid-key",
        "project": "craft_world",
        "function": "get_uuid"
    }
    response = requests.post(f"{BASE_URL}/execute", json=payload)
    print("POST /execute response with invalid API key:")
    print(f"Status code: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

    # Test with invalid API key for /run
    payload = {
        "api_key": "invalid-key",
        "project": "craft_world",
        "function": "get_uuid"
    }
    response = requests.post(f"{BASE_URL}/run", json=payload)
    print("POST /run response with invalid API key:")
    print(f"Status code: {response.status_code}")
    print(json.dumps(response.json(), indent=2))
