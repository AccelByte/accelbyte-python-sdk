# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class ModelsCustomFunction:
    """Flags controlling which CloudSave record lifecycle hooks are active for custom validation via the extend plugin."""

    after_bulk_read_game_binary_record: bool
    """Enable/disable after bulk read game binary record custom validation"""
    after_bulk_read_game_record: bool
    """Enable/disable after bulk read game record custom validation"""
    after_bulk_read_player_binary_record: bool
    """Enable/disable after bulk read player binary record custom validation"""
    after_bulk_read_player_record: bool
    """Enable/disable after bulk read player record custom validation"""
    after_read_game_binary_record: bool
    """Enable/disable after read game binary record custom validation"""
    after_read_game_record: bool
    """Enable/disable after read game record custom validation"""
    after_read_player_binary_record: bool
    """Enable/disable after read player binary record custom validation"""
    after_read_player_record: bool
    """Enable/disable after read player record custom validation"""
    before_write_admin_game_record: bool
    """Enable/disable before write admin game record custom validation"""
    before_write_admin_player_record: bool
    """Enable/disable before write admin player record custom validation"""
    before_write_game_binary_record: bool
    """Enable/disable before write game binary record custom validation"""
    before_write_game_record: bool
    """Enable/disable before write game record custom validation"""
    before_write_player_binary_record: bool
    """Enable/disable before write player binary record custom validation"""
    before_write_player_record: bool
    """Enable/disable before write player record custom validation"""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ModelsCustomFunction":
        return cls(
            after_bulk_read_game_binary_record=d.get("afterBulkReadGameBinaryRecord"),
            after_bulk_read_game_record=d.get("afterBulkReadGameRecord"),
            after_bulk_read_player_binary_record=d.get(
                "afterBulkReadPlayerBinaryRecord"
            ),
            after_bulk_read_player_record=d.get("afterBulkReadPlayerRecord"),
            after_read_game_binary_record=d.get("afterReadGameBinaryRecord"),
            after_read_game_record=d.get("afterReadGameRecord"),
            after_read_player_binary_record=d.get("afterReadPlayerBinaryRecord"),
            after_read_player_record=d.get("afterReadPlayerRecord"),
            before_write_admin_game_record=d.get("beforeWriteAdminGameRecord"),
            before_write_admin_player_record=d.get("beforeWriteAdminPlayerRecord"),
            before_write_game_binary_record=d.get("beforeWriteGameBinaryRecord"),
            before_write_game_record=d.get("beforeWriteGameRecord"),
            before_write_player_binary_record=d.get("beforeWritePlayerBinaryRecord"),
            before_write_player_record=d.get("beforeWritePlayerRecord"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.after_bulk_read_game_binary_record is not None:
            out[
                "afterBulkReadGameBinaryRecord"
            ] = self.after_bulk_read_game_binary_record
        if self.after_bulk_read_game_record is not None:
            out["afterBulkReadGameRecord"] = self.after_bulk_read_game_record
        if self.after_bulk_read_player_binary_record is not None:
            out[
                "afterBulkReadPlayerBinaryRecord"
            ] = self.after_bulk_read_player_binary_record
        if self.after_bulk_read_player_record is not None:
            out["afterBulkReadPlayerRecord"] = self.after_bulk_read_player_record
        if self.after_read_game_binary_record is not None:
            out["afterReadGameBinaryRecord"] = self.after_read_game_binary_record
        if self.after_read_game_record is not None:
            out["afterReadGameRecord"] = self.after_read_game_record
        if self.after_read_player_binary_record is not None:
            out["afterReadPlayerBinaryRecord"] = self.after_read_player_binary_record
        if self.after_read_player_record is not None:
            out["afterReadPlayerRecord"] = self.after_read_player_record
        if self.before_write_admin_game_record is not None:
            out["beforeWriteAdminGameRecord"] = self.before_write_admin_game_record
        if self.before_write_admin_player_record is not None:
            out["beforeWriteAdminPlayerRecord"] = self.before_write_admin_player_record
        if self.before_write_game_binary_record is not None:
            out["beforeWriteGameBinaryRecord"] = self.before_write_game_binary_record
        if self.before_write_game_record is not None:
            out["beforeWriteGameRecord"] = self.before_write_game_record
        if self.before_write_player_binary_record is not None:
            out[
                "beforeWritePlayerBinaryRecord"
            ] = self.before_write_player_binary_record
        if self.before_write_player_record is not None:
            out["beforeWritePlayerRecord"] = self.before_write_player_record
        return out
