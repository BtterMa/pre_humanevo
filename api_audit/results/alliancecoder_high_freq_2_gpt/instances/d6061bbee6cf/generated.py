def _recursive_to_string(doprint, arg):
    from sympy.core.basic import Basic

    if isinstance(arg, Basic):
        return doprint(arg)
    elif isinstance(arg, list):
        return '[%s]' % ', '.join(_recursive_to_string(doprint, e) for e in arg)
    elif isinstance(arg, tuple):
        if len(arg) == 1:
            return '(%s,)' % _recursive_to_string(doprint, arg[0])
        return '(%s)' % ', '.join(_recursive_to_string(doprint, e) for e in arg)
    elif isinstance(arg, dict):
        items = ['%s: %s' % (_recursive_to_string(doprint, k),
                             _recursive_to_string(doprint, v))
                 for k, v in arg.items()]
        return '{%s}' % ', '.join(items)
    elif isinstance(arg, str):
        return repr(arg)
    elif isinstance(arg, (int, float, complex, bool)) or arg is None:
        return repr(arg)

    raise NotImplementedError("unhandled type: %s, %s" % (type(arg), arg))
