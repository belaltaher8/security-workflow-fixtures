"""Intentional static-analysis fixture. Do not execute or import."""

import tempfile


def excluded_temporary_path():
    return tempfile.mktemp(prefix="excluded-fixture-")
