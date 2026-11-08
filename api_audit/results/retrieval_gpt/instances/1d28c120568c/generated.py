def code_role(name: str, rawtext: str, text: str, lineno: int,
              inliner: docutils.parsers.rst.states.Inliner,
              options: Dict = {}, content: List[str] = []) -> Tuple[List[Node], List[system_message]]:
    from docutils import nodes, utils
    from docutils.parsers.rst.roles import set_classes

    options = options or {}
    set_classes(options)

    language = None
    code_text = utils.unescape(text)

    if ":" in code_text:
        possible_lang, possible_code = code_text.split(":", 1)
        if possible_lang.strip() and possible_code.strip():
            language = possible_lang.strip()
            code_text = possible_code.lstrip()

    if language:
        node = nodes.literal(rawtext, code_text, classes=["code", language], **options)
        node["language"] = language
    else:
        node = nodes.literal(rawtext, code_text, classes=["code"], **options)

    return [node], []
