"""
Manual test: Add task via MCP tool
"""
from mcp_server import add_task


def manual_test_add_task():
    """Manual test for add_task functionality"""
    print("Testing add_task functionality...")
    
    # Test case 1: Valid task creation
    result = add_task(user_id="test-user-123", title="Test Task", description="Test Description")
    print(f"Add task result: {result}")
    
    if result["status"] == "success":
        print("✓ Add task test passed")
    else:
        print("✗ Add task test failed")
    
    # Test case 2: Missing user_id
    result = add_task(user_id="", title="Test Task", description="Test Description")
    print(f"Add task with missing user_id result: {result}")
    
    if result["status"] == "error" and result["code"] == 400:
        print("✓ Add task validation test passed")
    else:
        print("✗ Add task validation test failed")
    
    # Test case 3: Missing title
    result = add_task(user_id="test-user-123", title="", description="Test Description")
    print(f"Add task with missing title result: {result}")
    
    if result["status"] == "error" and result["code"] == 400:
        print("✓ Add task validation test passed")
    else:
        print("✗ Add task validation test failed")


if __name__ == "__main__":
    manual_test_add_task()