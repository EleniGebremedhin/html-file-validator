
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

print("\nGreater than sign inside quoted attribute:")
html_with_greater_than = '<p title="3 > 2">Hello</p>'

for token in tokenize(html_with_greater_than):
    print(token)


print("\nMultiline comment:")
html_with_comment = """<!--
This is a comment
-->
<p>Hello</p>"""

for token in tokenize(html_with_comment):
    print(token)


print("\nUnfinished comment:")
try:
    tokenize("<!-- This comment is not closed")
except ValueError as error:
    print(error)

print("\nEmpty markup:")
try:
    tokenize("<>")
except ValueError as error:
    print(error)


print("\nInvalid opening tag:")
try:
    tokenize("<123>")
except ValueError as error:
    print(error)


print("\nInvalid closing tag:")
try:
    tokenize("</123>")
except ValueError as error:
    print(error)


print("\nUnfinished tag:")
try:
    tokenize("<p")
except ValueError as error:
    print(error)

print("\nVoid and self-closing elements:")

void_html = """<br>
<br/>
<hr>
<hr/>
<img src="photo.png"/>
<meta charset="UTF-8">
<link href="style.css">
<input type="text">
"""

for token in tokenize(void_html):
    print(token)

print("\nAttributes without whitespace:")

invalid_html = '<p title="Hello"class="intro">Welcome</p>'

try:
    tokenize(invalid_html)
    print("Test failed: Invalid attributes were accepted")
except ValueError as error:
    print(error)