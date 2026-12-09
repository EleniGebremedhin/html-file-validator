
import sys


def main():
    if len(sys.argv) != 2:
        print("Usage: py main.py <html_file>")
        return

    file_path = sys.argv[1]

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            source = file.read()

        print("File read successfully")

    except (OSError, UnicodeDecodeError) as error:
        print(f"Error reading file: {error}")


if __name__ == "__main__":
    main()
