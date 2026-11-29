"""Production settings, used by the GitHub Actions deploy."""

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: E402,F401,F403

SITEURL = "https://letsbuildabrain.com"
RELATIVE_URLS = False

DELETE_OUTPUT_DIRECTORY = True

# GoatCounter analytics (https://letsbuildabrain.goatcounter.com)
GOATCOUNTER_CODE = "letsbuildabrain"
