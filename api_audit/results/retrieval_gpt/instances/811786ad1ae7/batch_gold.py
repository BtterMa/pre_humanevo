def __new__(metacls, classname, bases, classdict):
    labels = []
    for key in classdict._member_names:
        value = classdict[key]
        if (
            isinstance(value, (list, tuple)) and
            len(value) > 1 and
            isinstance(value[-1], (Promise, str))
        ):
            *value, label = value
            value = tuple(value)
        else:
            label = key.replace('_', ' ').title()
        labels.append(label)
        # Use dict.__setitem__() to suppress defenses against double
        # assignment in enum's classdict.
        dict.__setitem__(classdict, key, value)
    cls = super().__new__(metacls, classname, bases, classdict)
    cls._value2label_map_ = dict(zip(cls._value2member_map_, labels))
    # Add a label property to instances of enum which uses the enum member
    # that is passed in as "self" as the value to use when looking up the
    # label in the choices.
    cls.label = property(lambda self: cls._value2label_map_.get(self.value))
    return enum.unique(cls)
