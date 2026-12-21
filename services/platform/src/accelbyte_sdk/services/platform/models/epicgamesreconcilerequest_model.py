# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any


@dataclass(kw_only=True)
class EpicGamesReconcileRequest:
    """Request to reconcile Epic Games IAP purchases using a JWT token."""

    epic_games_jwt_token: str | None = None
    """JWT token issued by Epic Games for authenticating the reconcile request."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "EpicGamesReconcileRequest":
        return cls(
            epic_games_jwt_token=d.get("epicGamesJwtToken"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.epic_games_jwt_token is not None:
            out["epicGamesJwtToken"] = self.epic_games_jwt_token
        return out
