
from typing import Protocol

from data_processor import (
    NumericProcessor,
    TextProcessor,
    LogProcessor
)
from data_stream import DataStream as BaseDataStream


class ExportPlugin(Protocol):

    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class CSVExportPlugin:

    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")

        values = []

        for _, value in data:
            values.append(value)

        print(",".join(values))


class JSONExportPlugin:

    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")

        entries = []

        for index, value in data:
            escaped = value.replace("\\", "\\\\")
            escaped = escaped.replace('"', '\\"')
            escaped = escaped.replace("\n", "\\n")

            entries.append(f'"item_{index}": "{escaped}"')

        print("{" + ", ".join(entries) + "}")


class DataStream(BaseDataStream):

    def output_pipeline(
        self,
        nb: int,
        plugin: ExportPlugin
    ) -> None:

        for processor in self.processors:
            output_data = []

            for _ in range(nb):
                item = processor.output()

                if item[0] != -1:
                    output_data.append(item)

            if output_data:
                plugin.process_output(output_data)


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

    print("\n--- CSV EXPORT ---")
    stream.output_pipeline(3, CSVExportPlugin())

    print("\n--- REMAINING DATA ---")
    stream.print_processors_stats()

    print("\n--- JSON EXPORT ---")
    stream.output_pipeline(5, JSONExportPlugin())

    print("\n--- FINAL STATS ---")
    stream.print_processors_stats()
