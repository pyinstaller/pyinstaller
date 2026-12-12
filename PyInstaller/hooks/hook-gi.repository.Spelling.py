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

from pathlib import Path

from PyInstaller import compat
from PyInstaller.depend.bindepend import resolve_library_path
from PyInstaller.utils.hooks.gi import GiModuleInfo

module_info = GiModuleInfo("Spelling", "1")
if module_info.available:
    binaries, datas, hiddenimports = module_info.collect_typelib_data()

    if compat.is_win:
        # Resolve Enchant beside the collected libspelling DLL first, as the binary dependency analysis does.
        search_paths = [Path(src).parent for src, _ in binaries]
        enchant_dll = resolve_library_path('libenchant-2-2.dll', search_paths)
        if enchant_dll:
            provider_dir = Path('lib', 'enchant-2')
            provider = Path(enchant_dll).parent.parent / provider_dir / 'enchant_winspell.dll'
            if provider.is_file():
                binaries.append((str(provider), str(provider_dir)))
