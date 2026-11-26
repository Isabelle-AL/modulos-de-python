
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
    processor = NumericProcessor()

    processor.ingest([10, 20, 30])

    print(processor.data)
    print(processor.output())
    print(processor.output())
    print(processor.data)

    print("\nTesting individual number:")
    processor.ingest(42)
    print(processor.data)

    print("\nTesting invalid data:")
    try:
        processor.ingest("hello")
    except ValueError as e:
        print(e)

    print("\nTesting Text Processor:")

    text_processor = TextProcessor()

    text_processor.ingest(["Hello", "Nexus", "World"])

    print(text_processor.data)
    print(text_processor.output())
    print(text_processor.output())
    print(text_processor.data)

    print("\nTesting Log Processor:")

    log_processor = LogProcessor()

    logs = [
        {
            "log_level": "NOTICE",
            "log_message": "Connection to server"
        },
        {
            "log_level": "ERROR",
            "log_message": "Unauthorized access"
        }
    ]

    log_processor.ingest(logs)

    print(log_processor.data)
    print(log_processor.output())
    print(log_processor.output())
