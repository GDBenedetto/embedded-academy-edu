"""Sphinx configuration for the English documentation tree."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "shared"))

from conf_common import make_config  # noqa: E402

globals().update(make_config("en"))
