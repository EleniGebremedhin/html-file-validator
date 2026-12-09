
from stack import Stack


def validate(tokens):
    stack = Stack()

    void_elements = ["br", "hr", "img", "meta", "link", "input"]

    doctype_seen = False
    root_seen = False
    root_closed = False
    root_children = 0

    for token in tokens:
        token_type = token["type"]
        line = token["line"]

        if token_type == "comment":
            continue

        if token_type == "doctype":
            if doctype_seen:
                raise ValueError(f"Line {line}: Duplicate DOCTYPE")

            if root_seen:
                raise ValueError(f"Line {line}: DOCTYPE must appear before html")

            doctype_seen = True

        elif token_type == "text":
            if token["value"].strip():
                if stack.is_empty():
                    raise ValueError(f"Line {line}: Text outside html")

                parent = stack.peek()["name"]

                if parent == "html":
                    raise ValueError(f"Line {line}: Text directly inside html")

                if parent == "head":
                    raise ValueError(f"Line {line}: Text directly inside head")

        elif token_type == "opening":
            name = token["name"]

            if name == "html":
                if not doctype_seen:
                    raise ValueError(f"Line {line}: Missing DOCTYPE before html")

                if root_seen or root_closed or not stack.is_empty():
                    raise ValueError(f"Line {line}: Invalid html root")

                if token["self_closing"]:
                    raise ValueError(f"Line {line}: html cannot be self-closing")

                root_seen = True
                stack.push({"name": name, "line": line})

            elif name == "head" or name == "body":
                if stack.is_empty() or stack.peek()["name"] != "html":
                    raise ValueError(f"Line {line}: {name} must be directly inside html")

                if name == "head":
                    if root_children != 0:
                        raise ValueError(f"Line {line}: head must be the first child of html")

                    root_children += 1

                else:
                    if root_children != 1:
                        raise ValueError(f"Line {line}: body must come after head")

                    root_children += 1

                if token["self_closing"]:
                    raise ValueError(f"Line {line}: {name} cannot be self-closing")

                stack.push({"name": name, "line": line})

            else:
                if stack.is_empty() or root_closed:
                    raise ValueError(f"Line {line}: Element outside html")

                if stack.peek()["name"] == "html":
                    raise ValueError(f"Line {line}: Only head and body are allowed inside html")

                if name in void_elements:
                    continue

                if token["self_closing"]:
                    raise ValueError(f"Line {line}: Element <{name}> needs a closing tag")

                stack.push({"name": name, "line": line})

        elif token_type == "closing":
            name = token["name"]

            if name in void_elements:
                raise ValueError(f"Line {line}: Void element <{name}> cannot have a closing tag")

            if stack.is_empty():
                raise ValueError(f"Line {line}: Unexpected closing tag </{name}>")

            current = stack.peek()

            if current["name"] != name:
                raise ValueError(
                    f"Line {line}: Expected </{current['name']}>, found </{name}>"
                )

            stack.pop()

            if name == "html":
                if root_children != 2:
                    raise ValueError(f"Line {line}: html must contain head followed by body")

                root_closed = True

    if not doctype_seen:
        raise ValueError("Line 1: Missing <!DOCTYPE html>")

    if not root_seen:
        raise ValueError("Line 1: Missing html root")

    if not stack.is_empty():
        current = stack.peek()
        raise ValueError(
            f"Line {current['line']}: Unclosed tag <{current['name']}>"
        )

    if not root_closed:
        raise ValueError("Line 1: Unclosed html root")

    return True
