#!/usr/bin/env python3

import sys


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    filename = sys.argv[1]

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")

    file = None

    try:
        file = open(filename, "r")
        content = file.read()

        lines = content.splitlines()
        new_content = ""
        for line in lines:
            new_content = new_content + line + "#\n"

        print()
        print(new_content)
        print()

        save_filename = input("Enter new file name (or empty): ")

        if save_filename == "":
            print("Not saving data.")
        else:
            output_file = None
            try:
                print(f"Saving data to '{save_filename}'")
                output_file = open(save_filename, "w")
                output_file.write(new_content)
                print(f"Data saved in file '{save_filename}'.")
            except (OSError, UnicodeError) as error:
                print(f"Error saving file '{save_filename}': {error}")
            finally:
                if output_file is not None:
                    output_file.close()

    except (FileNotFoundError, PermissionError) as error:
        print(f"Error opening file '{filename}': {error}")

    finally:
        if file is not None:
            file.close()
            print(f"File '{filename}' closed.")


if __name__ == "__main__":
    main()
