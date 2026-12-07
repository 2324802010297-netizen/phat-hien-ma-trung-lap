CONSTANT_TYPES = ("integer", "float", "string", "concatenated_string", "true", "false", "none")


def normalize(tokens):
    result = []
    for token in tokens:
        token_type = token["type"]
        if token_type in ("docstring", "comment"):
            continue
        if token_type == "identifier":
            text = "V"
        elif token_type in CONSTANT_TYPES:
            text = "C"
        else:
            text = token["text"]
        result.append({"text": text, "line": token["line"]})
    return result
