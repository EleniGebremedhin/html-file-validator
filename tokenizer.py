
def validate_attributes(content, line):
    position = 0

    while position < len(content):
        while position < len(content) and content[position].isspace():
            position += 1

        if position >= len(content):
            break

        start = position

        while position < len(content) and (
            content[position].isalnum() or content[position] in "-_:"
        ):
            position += 1

        if start == position or not content[start].isalpha():
            raise ValueError(f"Line {line}: Invalid attribute name")

        while position < len(content) and content[position].isspace():
            position += 1

        if position >= len(content) or content[position] != "=":
            raise ValueError(f"Line {line}: Attribute must have a value")

        position += 1

        while position < len(content) and content[position].isspace():
            position += 1

        if position >= len(content) or content[position] not in "\"'":
            raise ValueError(f"Line {line}: Attribute value must be quoted")

        quote = content[position]
        position += 1

        while position < len(content) and content[position] != quote:
            position += 1

        if position >= len(content):
            raise ValueError(f"Line {line}: Unfinished attribute value")

        position += 1

        if position < len(content) and not content[position].isspace():
            raise ValueError(f"Line {line}: Attributes must be separated by whitespace")


def tokenize(source):
    tokens = []
    position = 0
    line = 1

    while position < len(source):
        if source[position] != '<':
            start = position
            text_line = line

            while position < len(source) and source[position] != '<':
                if source[position] == '\n':
                    line += 1
                position += 1

            tokens.append({
                "type": "text",
                "value": source[start:position],
                "line": text_line
            })

            continue

        tag_line = line

        if source.startswith("<!--", position):
            end = source.find("-->", position + 4)

            if end == -1:
                raise ValueError(f"Line {tag_line}: Unfinished comment")

            value = source[position:end + 3]
            line += value.count('\n')
            position = end + 3

            tokens.append({
                "type": "comment",
                "value": value,
                "line": tag_line
            })

            continue

        start = position
        quote = None
        position += 1

        while position < len(source):
            char = source[position]

            if quote is not None:
                if char == quote:
                    quote = None
            elif char == '"' or char == "'":
                quote = char
            elif char == '<':
                raise ValueError(f"Line {tag_line}: Unexpected < inside markup")
            elif char == '>':
                break

            position += 1

        if position >= len(source):
            raise ValueError(f"Line {tag_line}: Unfinished markup")

        value = source[start:position + 1]
        line += value.count('\n')
        position += 1

        content = value[1:-1].strip()

        if not content:
            raise ValueError(f"Line {tag_line}: Empty markup")

        if content.lower() == "!doctype html":
            tokens.append({
                "type": "doctype",
                "value": value,
                "line": tag_line
            })

        elif content.startswith("!"):
            raise ValueError(f"Line {tag_line}: Invalid declaration")

        elif content.startswith("/"):
            name = content[1:].strip()

            if not name or not name[0].isalpha() or not all(
                char.isalnum() or char in "-_:"
                for char in name
            ):
                raise ValueError(f"Line {tag_line}: Invalid closing tag")

            tokens.append({
                "type": "closing",
                "name": name.lower(),
                "value": value,
                "line": tag_line
            })

        else:
            self_closing = content.endswith("/")

            if self_closing:
                content = content[:-1].rstrip()

            name_end = 0

            while name_end < len(content) and (
                content[name_end].isalnum() or content[name_end] in "-_:"
            ):
                name_end += 1

            name = content[:name_end]

            if not name or not name[0].isalpha():
                raise ValueError(f"Line {tag_line}: Invalid opening tag")

            if name_end < len(content) and not content[name_end].isspace():
                raise ValueError(f"Line {tag_line}: Invalid opening tag")

            validate_attributes(content[name_end:], tag_line)

            tokens.append({
                "type": "opening",
                "name": name.lower(),
                "value": value,
                "self_closing": self_closing,
                "line": tag_line
            })

    return tokens
