from data_processor import (
    DataProcessor,
    NumericProcessor,
    TextProcessor,
    LogProcessor
)
from typing import Any


class DataStream:

    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for item in stream:
            processed = False

            for processor in self.processors:
                if processor.validate(item):
                    processor.ingest(item)
                    processed = True
                    break

            if not processed:
                print(f"No processor found for: {item}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")

        if not self.processors:
            print("No processor found, no data")
            return

        for processor in self.processors:
            name = type(processor).__name__

            print(
                f"{name}: total {processor.count} items processed, "
                f"remaining {len(processor.data)} on processor"
            )


if __name__ == "__main__":
    stream = DataStream()

    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    stream.register_processor(numeric)
    stream.register_processor(text)
    stream.register_processor(log)

    batch = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead"
            },
            {
                "log_level": "INFO",
                "log_message": "User is connected"
            }
        ],
        42,
        ["Hi", "five"]
    ]

    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nNumeric:", numeric.data)
    print("\nText:", text.data)
    print("\nLogs:", log.data)

    print("\nConsuming data:")

    numeric.output()
    numeric.output()
    text.output()
    log.output()

    stream.print_processors_stats()
