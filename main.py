import sys
from tokenizer import tokenize
from validator import validate


def main():
    if len(sys.argv) != 2:
        print("Usage: py main.py <html_file>")
        return

    file_path = sys.argv[1]
    if not file_path.lower().endswith(".html"):
      print("Error: Please provide an .html file")
      return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            source = file.read()

    except (OSError, UnicodeDecodeError) as error:
        print(f"Error reading file: {error}")
        return

    try:
        tokens = tokenize(source)
        validate(tokens)

        print("Valid HTML under the assignment rules")

    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()