#-----------------------------------------------------------------------------
# Copyright (c) 2021-2023, PyInstaller Development Team.
#
# Distributed under the terms of the GNU General Public License (version 2
# or later) with exception for distributing the bootloader.
#
# The full license is in the file COPYING.txt, distributed with this software.
#
# SPDX-License-Identifier: (GPL-2.0-or-later WITH Bootloader-exception)
#-----------------------------------------------------------------------------

from typing import List, Optional

from PyInstaller.depend.imphookapi import PostGraphAPI
from PyInstaller.utils.hooks.qt import add_qt6_dependencies, pyside6_library_info as qt6_library_info
from PyInstaller.utils.hooks import get_hook_config

namespace = "PySide6"


def hook(hook_api: PostGraphAPI):
    exclude_plugins: Optional[List[str]] = get_hook_config(hook_api, f"{namespace}.QtQml", "exclude_plugins")
    include_qml_modules: Optional[List[str]] = get_hook_config(hook_api, f"{namespace}.QtQml", "include_qml_modules")
    exclude_qml_modules: Optional[List[str]] = get_hook_config(hook_api, f"{namespace}.QtQml", "exclude_qml_modules")

    hiddenimports, binaries, datas = add_qt6_dependencies(__file__, exclude_plugins=exclude_plugins)
    qml_binaries, qml_datas = qt6_library_info.collect_qtqml_files(
        include_qml_modules=include_qml_modules,
        exclude_qml_modules=exclude_qml_modules,
    )
    hook_api.add_imports(*hiddenimports)
    hook_api.add_binaries([*binaries, *qml_binaries])
    hook_api.add_datas([*datas, *qml_datas])
