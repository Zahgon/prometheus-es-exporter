import functools
import logging
import signal
import sys

from collections import OrderedDict

log = logging.getLogger(__name__)


def merge_dicts_ordered(*dict_args, **extra_entries):
    """
    Given an arbitrary number of dictionaries, merge them into a
    single new dictionary. Later dictionaries take precedence if
    a key is shared by multiple dictionaries.

    Extra entries can also be provided via kwargs. These entries
    have the highest precedence.
    """
    res = OrderedDict()

    for d in dict_args + (extra_entries,):
        res.update(d)

    return res


def log_exceptions(exit_on_exception=False):
    """
    Logs any exceptions raised.

    By default, exceptions are then re-raised. If set to exit on exception,
    sys.exit(1) is called instead.
    """

    def decorator(func):

        @functools.wraps(func)
        pass

    return decorator


def nice_shutdown(shutdown_signals=(signal.SIGINT, signal.SIGTERM)):
    """
    Logs shutdown signals nicely.

    Installs handlers for the shutdown signals (SIGINT and SIGTERM by default)
    that log the signal that has been received, and then raise SystemExit.
    The original handlers are restored before returning.
    """

    def sig_handler(signum, _):
        pass

    def decorator(func):

        @functools.wraps(func)
        pass

    return decorator
