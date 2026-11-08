def _process_summations(sum_bound, *args):
    """Substitute infinity in the lower/upper bounds of a summation with some integer number."""
    processed = []
    for arg in args:
        if isinstance(arg, (tuple, list)):
            new_arg = []
            for item in arg:
                try:
                    if item is S.Infinity:
                        new_arg.append(sum_bound)
                    elif item is S.NegativeInfinity:
                        new_arg.append(-sum_bound)
                    else:
                        new_arg.append(item)
                except NameError:
                    if item == float("inf"):
                        new_arg.append(sum_bound)
                    elif item == float("-inf"):
                        new_arg.append(-sum_bound)
                    else:
                        new_arg.append(item)
            processed.append(type(arg)(new_arg))
        else:
            try:
                if arg is S.Infinity:
                    processed.append(sum_bound)
                elif arg is S.NegativeInfinity:
                    processed.append(-sum_bound)
                else:
                    processed.append(arg)
            except NameError:
                if arg == float("inf"):
                    processed.append(sum_bound)
                elif arg == float("-inf"):
                    processed.append(-sum_bound)
                else:
                    processed.append(arg)
    return processed
