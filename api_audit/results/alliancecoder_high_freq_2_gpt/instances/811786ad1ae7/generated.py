def __new__(metacls, classname, bases, classdict):
    labels = classdict.pop("__labels__", {})
    cls = super().__new__(metacls, classname, bases, classdict)

    for member in cls:
        label = labels.get(member.name)
        if label is None:
            label = member.name.replace("_", " ").title()
        member._label_ = label

    cls.label = property(lambda self: self._label_)
    return cls
