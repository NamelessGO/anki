# Copyright: Anki Software, LLC and contributors
# License: GNU AGPL, version 3 or later; http://www.gnu.org/licenses/agpl.html

from __future__ import annotations

from unittest.mock import MagicMock

from aqt.main import AnkiQt
from aqt.qt import QCoreApplication, QEvent, sip


def test_profile_manager_close_without_quitting_deletes_window(qapp: object) -> None:
    # Regression test for #4141: keeping the closed ProfileManager alive on
    # macOS leaves its empty, disabled QMenuBar as the QCocoaMenuBar fallback
    # when BrowserPreviewer is focused after switching profiles.
    dialog = AnkiQt.ProfileManager()
    on_close = MagicMock()
    dialog.onClose.connect(on_close)

    dialog.closeWithoutQuitting()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

    on_close.assert_not_called()
    assert sip.isdeleted(dialog)
