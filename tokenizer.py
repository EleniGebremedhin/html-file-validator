def tokenize(source):
    tokens = []
    position = 0
    line = 1

    while position < len(source):
        if source[position] == '\n':
            line += 1
            position += 1
            continue
        if source[position] != '<':
            start = position
            text_line = line

            while position < len(source) and source[position] != '<':
                if source[position]  == '\n':
                    line += 1
                position += 1

            tokens.append({
                "type" : "text",
                "value" : source[start:position],
                "line" : text_line
            })
        else:
            start = position    
            tag_line = line
            quote = None

            while position < len(source):
                char = source[position]

                if char == '\n':
                    line += 1

                if quote:
                    if char == quote:
                        quote = None
                elif char == '"' or char == "'":
                    quote = char
                elif char == '>':
                    break

                position += 1

            if position >= len(source):
                raise ValueError(f"Line {tag_line}: Unfinished markup")

            value = source[start:position + 1]
            position += 1

            tokens.append({
                "type" : "markup",
                "value" : value,
                "line" : tag_line
            })

    return tokens