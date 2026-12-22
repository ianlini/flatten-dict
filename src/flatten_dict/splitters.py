def tuple_splitter(flat_key):
    return flat_key


def path_splitter(flat_key):
    from pathlib import PurePath

    keys = PurePath(flat_key).parts
    if not keys:
        # '' and '.' have no path parts, but flatten(reducer='path') can
        # produce them as flat keys; keep the key itself as a single key
        # (as the dot/underscore splitters do for '') so it round-trips.
        return (flat_key,)
    return keys


def dot_splitter(flat_key):
    keys = tuple(flat_key.split("."))
    return keys


def underscore_splitter(flat_key):
    keys = tuple(flat_key.split("_"))
    return keys


def make_splitter(delimiter):
    """Create a reducer with a custom delimiter.

    Parameters
    ----------
    delimiter : str
        Delimiter to use to split keys.

    Returns
    -------
    f : Callable
        Callable that can be passed to ``unflatten``'s ``splitter`` argument.
    """

    def f(flat_key):
        keys = tuple(flat_key.split(delimiter))
        return keys

    return f
