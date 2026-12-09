
import sys
from tokenizer import tokenize
from validator import validate


def main():
    if len(sys.argv) != 2:
        print("Usage: py main.py <html_file>")
        return

    file_path = sys.argv[1]

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            source = file.read()

        tokens = tokenize(source)
        validate(tokens)

        print("Valid HTML under the assignment rules")

    except (OSError, UnicodeDecodeError, ValueError) as error:
        print(error)


if __name__ == "__main__":
    main()
