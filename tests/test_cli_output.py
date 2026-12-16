# Copyright 2015,2016 Nir Cohen
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.


import io
import json
import logging
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from distro import distro


class TestCliOutput(unittest.TestCase):
    def test_repeated_main_does_not_reuse_stdout(self) -> None:
        first, second = io.StringIO(), io.StringIO()
        with patch.object(sys, "argv", ["distro", "-j"]), patch.object(distro, "_distro") as dist:
            dist.info.return_value = {"id": "example"}
            with redirect_stdout(first):
                distro.main()
            with redirect_stdout(second):
                distro.main()
        self.assertEqual(json.loads(first.getvalue()), json.loads(second.getvalue()))

    def test_output_independent_of_logging(self) -> None:
        stream = io.StringIO()
        with patch.object(sys, "argv", ["distro", "-j"]), patch.object(distro, "_distro") as dist:
            dist.info.return_value = {"id": "example"}
            with patch.object(logging.getLogger(distro.__name__), "disabled", True):
                with redirect_stdout(stream):
                    distro.main()
        self.assertEqual(json.loads(stream.getvalue()), {"id": "example"})
