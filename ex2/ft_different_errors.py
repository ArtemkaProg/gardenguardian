def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        print("Testing operation 0...")
        int("abc")
    if operation_number == 1:
        print("Testing operation 1...")
        print(2 / 0)
    if operation_number == 2:
        print("Testing operation 2...")
        file = open("test.txt")
    if operation_number == 3:
        print("Testing operation 3...")
        print("abc" + 3)
    if operation_number == 4:
        print("Testing operation 4...")


def test_error_types() -> None:
    for i in range(5):
        try:
            garden_operations(i)
            print("Operation completed successfully")
        except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError) as e:
            print(f"Caught {e.__class__.__name__}: {e}")
    print("\nAll error types tested successfully!")


print("=== Garden Error Types Demo ===")
test_error_types()
