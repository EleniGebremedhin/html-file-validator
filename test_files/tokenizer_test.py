
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tokenizer import tokenize

valid_html = '<html><body><p title="Hello" class=\'intro\'>Welcome</p></body></html>'

invalid_html = '<html><body><p title=Hello>Welcome</p></body></html>'

print("Valid attributes:")
for token in tokenize(valid_html):
    print(token)

print("\nInvalid attributes:")
try:
    tokenize(invalid_html)
except ValueError as error:
    print(error)
print("\nUnfinished attribute:")
try:
    tokenize('<html><body><p title="Hello></p></body></html>')
except ValueError as error:
    print(error)