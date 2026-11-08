def augment_descriptions_with_types(
    node: nodes.field_list,
    annotations: Dict[str, str],
) -> None:
    """Augment descriptions of parameters and return type with their respective types.

    Parameters:
        node : nodes.field_list
            The field list node containing the descriptions.
        annotations : Dict[str, str]
            A dictionary containing the parameter names and their corresponding types.

    Raises:
        None

    Returns:
        None
    """
    arguments: Dict[str, Dict[str, bool]] = {}

    fields = cast(Iterable[nodes.field], node)
    for field in fields:
        field_name = field[0].astext()
        parts = re.split(r" +", field_name)

        if not parts:
            continue

        if parts[0] == "param":
            if len(parts) == 2:
                arg = arguments.setdefault(parts[1], {})
                arg["param"] = True
            elif len(parts) > 2:
                name = " ".join(parts[2:])
                arg = arguments.setdefault(name, {})
                arg["param"] = True
                arg["type"] = True
        elif parts[0] == "type":
            name = " ".join(parts[1:])
            arg = arguments.setdefault(name, {})
            arg["type"] = True
        elif parts[0] == "rtype":
            arguments["return"] = {"type": True}

    for name, annotation in annotations.items():
        if name == "return":
            continue

        arg = arguments.get(name, {})
        if not arg.get("type"):
            field = nodes.field()
            field += nodes.field_name("", "type " + name)
            field += nodes.field_body("", nodes.paragraph("", annotation))
            node += field

        if not arg.get("param"):
            field = nodes.field()
            field += nodes.field_name("", "param " + name)
            field += nodes.field_body("", nodes.paragraph("", ""))
            node += field

    if "return" in annotations and "return" not in arguments:
        field = nodes.field()
        field += nodes.field_name("", "rtype")
        field += nodes.field_body("", nodes.paragraph("", annotations["return"]))
        node += field
