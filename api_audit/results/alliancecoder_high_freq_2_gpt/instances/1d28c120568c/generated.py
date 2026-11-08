def code_role(name: str, rawtext: str, text: str, lineno: int,
              inliner: docutils.parsers.rst.states.Inliner,
              options: Dict = {}, content: List[str] = []) -> Tuple[List[Node], List[system_message]]:
    options = options or {}
    classes = options.get('classes', [])

    language = None
    code = text

    if ':' in text:
        maybe_lang, maybe_code = text.split(':', 1)
        if maybe_lang.strip():
            language = maybe_lang.strip()
            code = maybe_code.lstrip()

    if language:
        node = nodes.literal(rawtext, code, classes=['code', language] + classes)
        node['language'] = language
    else:
        node = nodes.literal(rawtext, code, classes=['code'] + classes)

    return [node], []
