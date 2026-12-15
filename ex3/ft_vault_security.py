#!/usr/bin/env python3

def secure_archive(
        file_name: str,
        action_type: str = "read",
        content: str = ""
) -> tuple[bool, str]:
    if action_type == "read":
        try:
            with open(file_name, "r") as file:
                return (True, file.read())
        except (FileNotFoundError, PermissionError, IsADirectoryError,
                UnicodeDecodeError) as e:
            return (False, f"{e}")
    if action_type == "write":
        try:
            with open(file_name, "w") as file:
                file.write(content)
            return (True, "content successfully written to file")
        except OSError as e:
            return (False, f"{e}")
    else:
        return (False, "you can only use 'read' or 'write'")


def main() -> None:
    print("=== Cyber Archives Security ===")
    print()
    print("Using 'secure_archive' to read from a nonexistent file:")
    result = secure_archive("/not/existing/file", "read")
    print(result)
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    result = secure_archive("/etc/master.passwd", "read")
    print(result)
    print()
    print("Using 'secure_archive' to read from a regular file:")
    result = secure_archive("ancient_fragment.txt", "read")
    print(result)
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    result = secure_archive("new_file", "write", result[1])
    print(result)


if __name__ == "__main__":
    main()
