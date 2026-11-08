def add_base_argument(self, parser, *args, **kwargs):
    """Call the parser's add_argument() method, suppressing the help text according to BaseCommand.suppressed_base_arguments."""
    if args:
        option_strings = args
    else:
        option_strings = tuple()

    suppressed = getattr(self, "suppressed_base_arguments", ())
    for opt in option_strings:
        if opt in suppressed:
            kwargs["help"] = argparse.SUPPRESS
            break

    return parser.add_argument(*args, **kwargs)
