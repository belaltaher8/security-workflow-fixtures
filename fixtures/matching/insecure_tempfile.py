"""Intentional static-analysis fixture. Do not execute or import."""

import tempfile


def matching_temporary_path():
    return tempfile.mktemp(prefix="matching-fixture-")
