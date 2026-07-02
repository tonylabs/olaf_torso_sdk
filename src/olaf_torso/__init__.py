"""Reachy Mini SDK."""

from importlib.metadata import version

from olaf_torso.apps.app import ReachyMiniApp
from olaf_torso.olaf_torso import Dreambo

__version__ = version("olaf_torso")

__all__ = ["Dreambo", "ReachyMiniApp", "__version__"]
