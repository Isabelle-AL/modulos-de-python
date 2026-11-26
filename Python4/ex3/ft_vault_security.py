#!/usr/bin/env python3


def secure_archive(
    filename: str,
    action: str = "read",
    content: str = ""
) -> tuple[bool, str]:

    if action != "read" and action != "write":
        return (False, "Invalid action")

    if action == "write":
        try:
            with open(filename, "w") as file:
                file.write(content)
            return (True, "Content successfully written to file")
        except OSError as error:
            return (False, str(error))

    elif action == "read":
        try:
            with open(filename, "r") as file:
                data = file.read()
            return (True, data)
        except OSError as error:
            return (False, str(error))

    return (False, "Invalid action")


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file", "read"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd", "read"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    success, content = secure_archive("ancient_fragment.txt", "read")
    print((success, content))

    if success:
        print(
            "\nUsing 'secure_archive' to write previous content "
            "to a new file:"
            )
        print(secure_archive("new_archive.txt", "write", content))


if __name__ == "__main__":
    main()
