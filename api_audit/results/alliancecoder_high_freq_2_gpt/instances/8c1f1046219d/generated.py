def add_base_argument(self, parser, *args, **kwargs):
    """
    Call the parser's add_argument() method, suppressing the help text according to BaseCommand.suppressed_base_arguments.
    """
    if any(arg in self.suppressed_base_arguments for arg in args):
        kwargs["help"] = argparse.SUPPRESS
    parser.add_argument(*args, **kwargs)
