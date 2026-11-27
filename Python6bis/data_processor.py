
from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        self.data: list[tuple[int, str]] = []
        self.count: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self.data:
            return (-1, "")
        return self.data.pop(0)


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True

        if isinstance(data, list):
            for item in data:
                if not isinstance(item, (int, float)):
                    return False
            return True

        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        if isinstance(data, list):
            for item in data:
                self.data.append((self.count, str(item)))
                self.count += 1
        else:
            self.data.append((self.count, str(data)))
            self.count += 1


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True

        if isinstance(data, list):
            for item in data:
                if not isinstance(item, str):
                    return False
            return True

        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")

        if isinstance(data, list):
            for item in data:
                self.data.append((self.count, item))
                self.count += 1
        else:
            self.data.append((self.count, data))
            self.count += 1


class LogProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            if ("log_level" in data and
                    "log_message" in data):
                return (
                    isinstance(data["log_level"], str)
                    and isinstance(data["log_message"], str)
                )
            return False

        if isinstance(data, list):
            for item in data:
                if not self.validate(item):
                    return False
            return True

        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")

        if isinstance(data, list):
            for item in data:
                message = item["log_level"] + ": " + item["log_message"]
                self.data.append((self.count, message))
                self.count += 1
        else:
            message = data["log_level"] + ": " + data["log_message"]
            self.data.append((self.count, message))
            self.count += 1


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")

    # Numeric Processor
    numeric = NumericProcessor()

    print("\nTesting Numeric Processor...")
    print(f"Trying to validate input '42': "
          f"{numeric.validate(42)}")
    print(f"Trying to validate input 'Hello': "
          f"{numeric.validate('Hello')}")

    print("Test invalid ingestion of string 'foo' "
          "without prior validation:")

    try:
        numeric.ingest("foo")
    except ValueError as error:
        print(f"Got exception: {error}")

    numbers = [1, 2, 3, 4, 5]
    print(f"Processing data: {numbers}")
    numeric.ingest(numbers)

    print("Extracting 3 values...")
    for _ in range(3):
        index, value = numeric.output()
        print(f"Numeric value {index}: {value}")

    # Text Processor
    text = TextProcessor()

    print("\nTesting Text Processor...")
    print(f"Trying to validate input '42': "
          f"{text.validate(42)}")

    words = ["Hello", "Nexus", "World"]
    print(f"Processing data: {words}")
    text.ingest(words)

    print("Extracting 1 value...")
    index, value = text.output()
    print(f"Text value {index}: {value}")

    # Log Processor
    logs = LogProcessor()

    print("\nTesting Log Processor...")
    print(f"Trying to validate input 'Hello': "
          f"{logs.validate('Hello')}")

    log_entries = [
        {
            "log_level": "NOTICE",
            "log_message": "Connection to server"
        },
        {
            "log_level": "ERROR",
            "log_message": "Unauthorized access!!"
        }
    ]

    print(f"Processing data: {log_entries}")
    logs.ingest(log_entries)

    print("Extracting 2 values...")
    for _ in range(2):
        index, value = logs.output()
        print(f"Log entry {index}: {value}")
