# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import io
from accelbyte_sdk.core.types import LogField, LogLevel
from accelbyte_sdk.core.logging import ConsoleDebugger, NoOpDebugger


def test_console_debugger_writes_warn(capsys):
    d = ConsoleDebugger(level=LogLevel.WARN)
    d.warn("something bad")
    out = capsys.readouterr().out
    assert "WARN" in out
    assert "something bad" in out


def test_console_debugger_suppresses_below_level(capsys):
    d = ConsoleDebugger(level=LogLevel.WARN)
    d.debug("should not appear")
    out = capsys.readouterr().out
    assert out == ""


def test_console_debugger_redacts_authorization(capsys):
    d = ConsoleDebugger(level=LogLevel.TRACE)
    d.trace("req", LogField("Authorization", "Bearer realtoken123"))
    out = capsys.readouterr().out
    assert "realtoken123" not in out
    assert "Bearer ***" in out


def test_console_debugger_passes_non_auth_fields(capsys):
    d = ConsoleDebugger(level=LogLevel.DEBUG)
    d.debug("msg", LogField("X-Custom", "myvalue"))
    out = capsys.readouterr().out
    assert "myvalue" in out


def test_noop_debugger_does_nothing(capsys):
    d = NoOpDebugger()
    d.trace("a")
    d.debug("b")
    d.info("c")
    d.warn("d")
    d.error("e")
    out = capsys.readouterr().out
    assert out == ""


def test_console_debugger_set_level_and_level(capsys):
    d = ConsoleDebugger(level=LogLevel.WARN)
    assert d.level() is LogLevel.WARN
    d.set_level(LogLevel.DEBUG)
    assert d.level() is LogLevel.DEBUG
    d.debug("now visible")
    assert "now visible" in capsys.readouterr().out


def test_noop_debugger_level_off():
    d = NoOpDebugger()
    d.set_level(LogLevel.TRACE)
    assert d.level() is LogLevel.OFF


def test_debugger_without_level_override_asks_for_everything():
    from accelbyte_sdk.core.interfaces import Debugger

    class Legacy(Debugger):
        def trace(self, msg, *fields): pass
        def debug(self, msg, *fields): pass
        def info(self, msg, *fields): pass
        def warn(self, msg, *fields): pass
        def error(self, msg, *fields): pass

    d = Legacy()
    d.set_level(LogLevel.ERROR)
    assert d.level() is LogLevel.TRACE
