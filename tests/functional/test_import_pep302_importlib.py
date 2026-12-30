#-----------------------------------------------------------------------------
# Copyright (c) 2005-2026, PyInstaller Development Team.
#
# Distributed under the terms of the GNU General Public License (version 2
# or later) with exception for distributing the bootloader.
#
# The full license is in the file COPYING.txt, distributed with this software.
#
# SPDX-License-Identifier: (GPL-2.0-or-later WITH Bootloader-exception)
#-----------------------------------------------------------------------------

# Tests for the PEP-302 "Optional Extensions to the Importer Protocol" loader methods:
#
#   loader.is_package(fullmodname)
#   loader.get_code(fullmodname)
#   loader.get_source(fullmodname)
#
# These are the `importlib.util.find_spec()` counterparts to the legacy `pkgutil.get_loader()` tests in
# `test_import_pep302.py`, covering the same loader contract on all Python versions (including Python >= 3.14, where
# `pkgutil.get_loader()` was removed).
#
# Note: The modules need to be imported at the end of the resp. code. Otherwise `find_spec()` takes a different branch
#       (since the module is already in `sys.modules`) and what we want to test will not be tested.


def test_pep302_importlib_loader_builtin(pyi_builder):
    pyi_builder.test_source(
        """
        mod = 'sys'
        import importlib.util
        ldr = importlib.util.find_spec(mod).loader
        assert ldr
        assert ldr.is_package(mod) == False
        assert ldr.get_code(mod) is None
        assert ldr.get_source(mod) is None
        """
    )


def test_pep302_importlib_loader_frozen_module(pyi_builder):
    pyi_builder.test_source(
        """
        mod = 'compileall'
        import importlib.util
        ldr = importlib.util.find_spec(mod).loader
        assert ldr
        assert ldr.is_package(mod) == False
        assert ldr.get_code(mod) is not None
        assert ldr.get_source(mod) is None
        # Import at the very end, just to get the module frozen.
        import compileall
        """
    )


def test_pep302_importlib_loader_frozen_package(pyi_builder):
    pyi_builder.test_source(
        """
        mod = 'json'
        import importlib.util
        ldr = importlib.util.find_spec(mod).loader
        assert ldr
        assert ldr.is_package(mod) == True
        assert ldr.get_code(mod) is not None
        assert ldr.get_source(mod) is None
        # Import at the very end, just to get the module frozen.
        import json
        """
    )


def test_pep302_importlib_loader_frozen_submodule(pyi_builder):
    pyi_builder.test_source(
        """
        mod = 'json.encoder'
        import importlib.util
        ldr = importlib.util.find_spec(mod).loader
        assert ldr
        assert ldr.is_package(mod) == False
        assert ldr.get_code(mod) is not None
        assert ldr.get_source(mod) is None
        # Import at the very end, just to get the module frozen.
        import json.encoder
        """
    )


def test_pep302_importlib_loader_cextension(pyi_builder):
    pyi_builder.test_source(
        """
        mod = '_sqlite3'
        import importlib.util
        ldr = importlib.util.find_spec(mod).loader
        assert ldr
        assert ldr.is_package(mod) == False
        assert ldr.get_code(mod) is None
        assert ldr.get_source(mod) is None
        # Import at the very end, just to get the module frozen.
        import sqlite3
        """
    )
