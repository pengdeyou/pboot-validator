"""Namespace shim so pboot.validator imports work from a source checkout.

``extend_path`` merges this directory with the installed ``pboot`` package, so
``pboot.typing`` and the other components stay importable while testing from a
checkout. This file is not part of the wheel.
"""

from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)
