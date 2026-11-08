def augment_descriptions_with_types(
    node: nodes.field_list,
    annotations: Dict[str, str],
) -> None:
    for field in node:
        if not isinstance(field, nodes.field) or len(field) < 2:
            continue

        field_name_node = field[0]
        field_body_node = field[1]

        if not isinstance(field_name_node, nodes.field_name):
            continue
        if not isinstance(field_body_node, nodes.field_body):
            continue

        field_name = field_name_node.astext().strip()
        if not field_name:
            continue

        parts = field_name.split(None, 1)
        kind = parts[0].lower()
        arg = parts[1].strip() if len(parts) > 1 else ""

        if kind in ("param", "parameter", "arg", "argument", "keyword", "kwarg"):
            if not arg:
                continue
            param_name = arg.split(",", 1)[0].strip()
            if not param_name:
                continue
            annotation = annotations.get(param_name)
            if not annotation:
                continue

            if field_body_node.children and isinstance(field_body_node.children[0], nodes.paragraph):
                para = field_body_node.children[0]
            else:
                para = nodes.paragraph()
                field_body_node.insert(0, para)

            text = para.astext().strip()
            if text.startswith("(type:") or text.startswith("[type:"):
                continue
            para.insert(0, nodes.Text(f"(type: {annotation}) "))
        elif kind in ("return", "returns", "rtype"):
            annotation = annotations.get("return")
            if not annotation:
                continue

            if field_body_node.children and isinstance(field_body_node.children[0], nodes.paragraph):
                para = field_body_node.children[0]
            else:
                para = nodes.paragraph()
                field_body_node.insert(0, para)

            text = para.astext().strip()
            if text.startswith("(type:") or text.startswith("[type:"):
                continue
            para.insert(0, nodes.Text(f"(type: {annotation}) "))
