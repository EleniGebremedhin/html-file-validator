
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tokenizer import tokenize
from validator import validate

valid_html = '''<!DOCTYPE html>
<html>
<head>
    <title>My Website</title>
</head>
<body>
    Welcome to my website!
    <p>Hello World</p>
    <br>
</body>
</html>'''

invalid_html = '''<!DOCTYPE html>
<html>
<head>
    <title>My Website</title>
</head>
<body>
    <p>Hello</body>
</html>'''

print("Valid HTML test:")

try:
    tokens = tokenize(valid_html)
    validate(tokens)
    print("Valid HTML under the assignment rules")
except ValueError as error:
    print(error)

print("\nInvalid HTML test:")

try:
    tokens = tokenize(invalid_html)
    validate(tokens)
    print("Valid HTML under the assignment rules")
except ValueError as error:
    print(error)


test_cases = [
    ("Missing DOCTYPE", '<html><head></head><body></body></html>'),

    ("Missing head", '<!DOCTYPE html><html><body></body></html>'),

    ("Missing body", '<!DOCTYPE html><html><head></head></html>'),

    ("Wrong order", '<!DOCTYPE html><html><body></body><head></head></html>'),

    ("Extra root child", '<!DOCTYPE html><html><head></head><p>Hello</p><body></body></html>'),

    ("Duplicate DOCTYPE", '<!DOCTYPE html><!DOCTYPE html><html><head></head><body></body></html>'),

    ("Unclosed paragraph", '<!DOCTYPE html><html><head></head><body><p>Hello</body></html>')
]

for name, html in test_cases:
    print(f"\n{name}:")

    try:
        validate(tokenize(html))
        print("Valid HTML under the assignment rules")
    except ValueError as error:
        print(error)

extra_tests = [
    ("Uppercase tags", '<!doctype HTML><HTML><HEAD></HEAD><BODY><P>Hello</P></BODY></HTML>'),

    ("Text outside root", 'Hello<!DOCTYPE html><html><head></head><body></body></html>'),

    ("Closing void element", '<!DOCTYPE html><html><head></head><body><br></br></body></html>')
]

for name, html in extra_tests:
    print(f"\n{name}:")

    try:
        validate(tokenize(html))
        print("Valid HTML under the assignment rules")
    except ValueError as error:
        print(error)