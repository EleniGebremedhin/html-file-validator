# HTML File Validator

A Python command-line program that checks HTML files according to the rules defined in the assignment.

## Features

- Reads HTML files using UTF-8 encoding.
- Tokenizes HTML into opening tags, closing tags, text, comments, and DOCTYPE.
- Tracks line numbers for HTML tokens and errors.
- Uses a custom stack to check matching tags.
- Validates HTML document structure.
- Checks quoted attribute values.
- Supports HTML void elements.
- Detects malformed and unfinished markup.

## Project Structure

```text
html-file-validator/
├── main.py
├── stack.py
├── tokenizer.py
├── validator.py
└── test_files/
    ├── sample.html
    ├── invalid.html
    ├── tokenizer_test.py
    └── validator_test.py
```
