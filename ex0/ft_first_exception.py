def check_temperature(temp_str):
    try:
        temp = int(temp_str)
    except Exception:
        print(f"Error: '{temp_str}' is not a valid number\n")
        return
    if temp < 0:
        print(f"Error: {temp}°C is too cold for plants (min 0°C)")
    elif temp > 40:
        print(f"Error: {temp}°C is too hot for plants (max 40°C)")
    else:
        print(f"Temperature {temp}°C is perfect for plants!")
        return temp


def test_temperature_input():
    print("=== Garden Temperature Checker ===")

    tests = ["25", "abc", "100", "-50"]

    for value in tests:
        print(f"\nTesting temperature: {value}")
        check_temperature(value)

    print("\nAll tests completed - program didn't crash!")


test_temperature_input()
