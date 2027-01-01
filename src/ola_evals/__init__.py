"""Evaluation and testing engine for a deployed OpenShift Lightspeed system."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("lightspeed-evals")
except PackageNotFoundError:  # pragma: no cover - running from a source tree
    __version__ = "0.0.0"
