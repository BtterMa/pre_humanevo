def normalize_table_name(self, table_name):
    cleaned = []
    capitalize_next = True
    for char in str(table_name):
        if char.isalnum():
            cleaned.append(char.upper() if capitalize_next else char.lower())
            capitalize_next = False
        else:
            capitalize_next = True
    normalized = "".join(cleaned)
    if not normalized:
        return "Model"
    if normalized[0].isdigit():
        normalized = "Model" + normalized
    return normalized
