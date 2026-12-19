# Copyright: Anki Software, LLC and contributors
# License: GNU AGPL, version 3 or later; http://www.gnu.org/licenses/agpl.html

from __future__ import annotations

from unittest.mock import MagicMock

import pytest

from aqt.main import AnkiQt


def test_profile_manager_close_without_quitting_deletes_window(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Regression test for #4141: keeping the closed ProfileManager alive on
    # macOS leaves its empty, disabled QMenuBar as the QCocoaMenuBar fallback
    # when BrowserPreviewer is focused after switching profiles.
    dialog = AnkiQt.ProfileManager.__new__(AnkiQt.ProfileManager)
    events: list[tuple[str, bool]] = []
    monkeypatch.setattr(
        dialog,
        "close",
        MagicMock(side_effect=lambda: events.append(("close", dialog.closeFires))),
    )
    monkeypatch.setattr(
        dialog,
        "deleteLater",
        MagicMock(
            side_effect=lambda: events.append(("deleteLater", dialog.closeFires))
        ),
    )

    dialog.closeWithoutQuitting()

    assert events == [("close", False), ("deleteLater", True)]
    assert dialog.closeFires is True
