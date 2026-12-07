import tree_sitter_python as tspython
from tree_sitter import Language, Parser

PY_LANGUAGE = Language(tspython.language())
_parser = Parser(PY_LANGUAGE)

STRING_TYPES = ("string", "concatenated_string")


class CodeParseError(Exception):
    pass


def _is_docstring(node):
    stmt = node.parent
    if stmt is None or stmt.type != "expression_statement" or stmt.named_child_count != 1:
        return False
    body = stmt.parent
    if body is None:
        return False
    if body.type == "block":
        if body.parent is None or body.parent.type not in ("function_definition", "class_definition"):
            return False
    elif body.type != "module":
        return False
    for child in body.named_children:
        if child.type == "comment":
            continue
        return child.id == stmt.id
    return False


def _collect(node, tokens):
    if node.type == "comment":
        return
    if node.type in STRING_TYPES or node.child_count == 0:
        token_type = node.type
        if node.type in STRING_TYPES and _is_docstring(node):
            token_type = "docstring"
        text = node.text.decode("utf-8", errors="replace")
        if text == "" and node.type not in STRING_TYPES:
            return
        tokens.append({"type": token_type, "text": text, "line": node.start_point[0] + 1})
        return
    for child in node.children:
        _collect(child, tokens)


def tokenize(source_code):
    if isinstance(source_code, str):
        source_code = source_code.encode("utf-8")
    tree = _parser.parse(source_code)
    if tree.root_node.has_error:
        raise CodeParseError("Ma nguon co loi cu phap")
    tokens = []
    _collect(tree.root_node, tokens)
    return tokens
