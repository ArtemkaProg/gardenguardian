def input_temperature(temp_str: str) -> int:
    print(f"\nInput data is '{temp_str}'")
    result = int(temp_str)
    if result < 0:
        raise ValueError(f"{result}°C is too cold for plants (min 0°C)")
    elif result > 40:
        raise ValueError(f"{result}°C is too hot for plants (max 40°C)")
    else:
        print(f"Temperature is now {result}°C")
    return result


def test_temperature() -> None:
    try:
        input_temperature("25")
    except ValueError as err:
        print(f"Caught input_temperature error: {err}")
    try:
        input_temperature("100")
    except ValueError as err:
        print(f"Caught input_temperature error: {err}")
    try:
        input_temperature("-50")
    except ValueError as err:
        print(f"Caught input_temperature error: {err}")
    try:
        input_temperature("abc")
    except ValueError as err:
        print(f"Caught input_temperature error: {err}")


print("=== Garden Temperature ===")
test_temperature()
print("\nAll tests completed - program didn't crash!")
