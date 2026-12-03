.. _finding-the-change-that-broke-your-app:

=================================================
Finding the Change That Broke Your Application
=================================================

If you know that an older version of PyInstaller — a release or a commit from
the develop branch — worked for you, you can *bisect* the history to find the
single change (commit) that caused the problem. Bisecting is a standard Git
feature; all you need is a :ref:`development setup <development guide>` and a
way to decide, automatically, whether a build is good or bad.


Bisecting by hand
=================

Start the bisection, marking the current revision as bad and a revision that
you know worked as good::

    git bisect start
    git bisect bad            # the current version is broken
    git bisect good 12345678  # 12345678 is known to work

Git checks out a revision in the middle of that range. Build and run your
application, then tell Git how it behaved::

    git bisect good   # the application works
    git bisect bad    # the application is still broken

Repeat until Git reports the first bad commit::

    1234567890abcdef is the first bad commit

Inspect that commit with ``git show`` to see what changed.


Bisecting automatically
=======================

Marking each revision by hand is tedious, so let Git run the bisection for
you. Save the following script as ``run-bisect.sh`` and adapt the build and
invocation steps to your application:

.. code-block:: bash

    #!/usr/bin/bash
    COMPILE_BOOTLOADER=
    if [ -n "$COMPILE_BOOTLOADER" ] ; then
        cd bootloader
        ./waf --no-lsb all
        cd -
    fi
    pyinstaller --noconfirm my-app.py
    dist/my-app/my-app
    exit $?

Then start the automated bisection::

    git bisect run sh ./run-bisect.sh

The script must exit with ``0`` when the application works and with a non-zero
status when it fails. If your application fails with a specific exit code,
make sure the script propagates it, as the example above does.

.. note::

    Bisecting can be slow when every revision requires a full rebuild. Set
    ``COMPILE_BOOTLOADER`` only when the change you are hunting may be in the
    bootloader; otherwise PyInstaller's bundled or cached bootloader is
    reused and each step is much faster.

When the bisection finishes, Git prints the first bad commit and leaves the
repository in a detached ``HEAD``. Return to your branch with::

    git bisect reset
