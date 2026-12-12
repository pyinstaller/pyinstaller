#-----------------------------------------------------------------------------
# Copyright (c) 2026, PyInstaller Development Team.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
#
# The full license is in the file COPYING.txt, distributed with this software.
#
# SPDX-License-Identifier: Apache-2.0
#-----------------------------------------------------------------------------


def _pyi_rthook():
    import sys

    if sys.platform != 'win32':
        return

    from ctypes import CDLL, c_char_p
    from pathlib import Path

    bundle_dir = Path(sys._MEIPASS)
    if not (bundle_dir / 'lib' / 'enchant-2' / 'enchant_winspell.dll').is_file():
        return

    # Enchant's configured prefix can point to the original MSYS2 installation. Set it before libspelling
    # creates the default provider so Enchant discovers the bundled WinSpell provider.
    try:
        set_prefix = CDLL(str(bundle_dir / 'libenchant-2-2.dll')).enchant_set_prefix_dir
    except (OSError, AttributeError) as e:
        import warnings
        warnings.warn(f"Could not configure bundled Enchant: {e}", RuntimeWarning)
        return

    set_prefix.argtypes = [c_char_p]
    set_prefix.restype = None
    set_prefix(bundle_dir.as_posix().encode('utf-8'))


_pyi_rthook()
del _pyi_rthook
