# SPDX-License-Identifier: MIT
"""Tests of the addon without FreeCAD: finding the tracker, and that no program is shipped.

    python3 -m unittest discover -s tests
"""
import os
import sys
import tempfile
import types
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
VALUES = {}


class _Params:
    def GetString(self, name, default=""):
        return VALUES.get(name, default)

    GetBool = GetInt = GetFloat = GetString


class _Stub(types.ModuleType):
    """A module in which every missing name is an empty class."""

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        value = type(name, (), {})
        setattr(self, name, value)
        return value


for _name in ("FreeCAD", "FreeCADGui", "PySide", "PySide.QtCore", "PySide.QtGui", "PySide.QtNetwork",
              "PySide.QtWidgets", "pivy", "pivy.coin"):
    sys.modules[_name] = _Stub(_name)
for _name in ("QtCore", "QtGui", "QtNetwork", "QtWidgets"):
    setattr(sys.modules["PySide"], _name, sys.modules["PySide." + _name])
sys.modules["pivy"].coin = sys.modules["pivy.coin"]
sys.modules["FreeCAD"].ParamGet = lambda _path: _Params()
sys.path.insert(0, ROOT)
from freecad.HandNav import gui, prefs  # noqa: E402


class TrackerFolderTest(unittest.TestCase):
    def setUp(self):
        VALUES.clear()
        self._platform, sys.platform = sys.platform, "darwin"
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = self._tmp.name

    def tearDown(self):
        sys.platform = self._platform
        self._tmp.cleanup()
        VALUES.clear()

    def install(self, version):
        os.makedirs(os.path.join(self.dir, ".venv", "bin"))
        python = os.path.join(self.dir, ".venv", "bin", "python")
        with open(python, "w"):
            pass
        os.chmod(python, 0o700)
        with open(os.path.join(self.dir, "VERSION"), "w") as f:
            f.write(version + "\n")

    def test_default_folder(self):
        self.assertEqual(prefs.tracker_dir(), os.path.expanduser("~/Library/Application Support/HandNav"))

    def test_chosen_folder(self):
        VALUES["TrackerDir"] = "  ~/tools/tracker "
        self.assertEqual(prefs.tracker_dir(), os.path.expanduser("~/tools/tracker"))

    def test_missing(self):
        self.assertIn(self.dir, gui.tracker_problem(self.dir))

    def test_other_version(self):
        self.install("1")
        self.assertIn("does not fit", gui.tracker_problem(self.dir))

    def test_fits(self):
        self.install(gui.TRACKER_VERSION)
        self.assertEqual(gui.tracker_problem(self.dir), "")

    def test_secret_is_private_and_kept(self):
        token = gui._secret(self.dir)
        self.assertGreaterEqual(len(token), 16)
        self.assertEqual(gui._secret(self.dir), token)
        self.assertEqual(os.stat(os.path.join(self.dir, "secret")).st_mode & 0o777, 0o600)


class ContentTest(unittest.TestCase):
    def test_no_program_or_installer_in_the_addon(self):
        """Rule of the FreeCAD addon index: the addon must not install compiled programs."""
        self.assertFalse(os.path.exists(os.path.join(ROOT, "tracker")))
        for folder, _, files in os.walk(os.path.join(ROOT, "freecad")):
            if os.path.basename(folder) != "__pycache__":
                for name in files:
                    self.assertIn(os.path.splitext(name)[1], (".py", ".svg"), os.path.join(folder, name))


if __name__ == "__main__":
    unittest.main()
