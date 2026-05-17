import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper
# -*- coding: utf-8 -*-

"""
AWS-Auto-Tag.main
~~~~~~~~~~~~~~~~~~~
local test methods

:license: MIT, see LICENSE for more details.
"""
import json
from worker import *

if __name__ == "__main__":
    print(Worker.list_available())
