#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    temperature = int(temp_str)

    if temperature < 0:
        raise Exception(f"{temperature}°C is too cold for plants (min 0°C)")

    elif temperature > 40:
        raise Exception(f"{temperature}°C is too hot for plants (max 40°C)")

    return temperature


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    print()

    temperatures = ["25", "abc", "100", "-50"]

    for temp_str in temperatures:
        print(f"Input data is '{temp_str}'")

        try:
            temperature = input_temperature(temp_str)
            print(f"Temperature is now {temperature}°C")
            print()
        except Exception as e:
            print(f"Caught input_temperature error: {e}")
            print()

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
