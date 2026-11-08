def __new__(metacls, classname, bases, classdict):
    """Overrides the __new__ method to customize the creation of Enum classes, particularly to handle the creation of labels based on member names or specified labels, and to add a label property to instances of the Enum class.

    Create a new enumeration class with additional features.

    Parameters:
        metacls : type
            The metaclass of the enumeration class.
        classname : str
            The name of the enumeration class.
        bases : tuple
            The base classes of the enumeration class.
        classdict : dict
            The dictionary containing the class attributes and methods.

    Returns:
        type: A new enumeration class with added functionality.
    """
    cls = super().__new__(metacls, classname, bases, classdict)

    def _label(self):
        if hasattr(self, "_label_"):
            return self._label_
        if hasattr(self, "label"):
            return self.label
        return getattr(self, "name", str(self))

    if not hasattr(cls, "label"):
        try:
            cls.label = property(_label)
        except Exception:
            pass

    for member_name, member in getattr(cls, "__members__", {}).items():
        if not hasattr(member, "_label_"):
            try:
                member._label_ = member_name.replace("_", " ").title()
            except Exception:
                pass

    return cls
