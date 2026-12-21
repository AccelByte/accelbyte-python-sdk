# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .apimatchfunctionoverride_model import APIMatchFunctionOverride


@dataclass(kw_only=True)
class APIMatchPool:
    """Matchmaking pool configuration, defining rules, match functions, and ticket timeout settings."""

    auto_accept_backfill_proposal: bool
    """Whether to automatically accept backfill proposals without requiring explicit player acceptance."""
    backfill_proposal_expiration_seconds: int
    """Number of seconds before a backfill proposal expires if not accepted or rejected."""
    backfill_ticket_expiration_seconds: int
    """Number of seconds before a backfill ticket expires. Defaults to 300."""
    best_latency_calculation_method: str | None = None
    """Method used to calculate the best latency when selecting a region for the match."""
    crossplay_disabled: bool | None = None
    """Whether this pool disables cross-platform play. Defaults to false."""
    match_function: str
    """Name of the match function used for matchmaking in this pool."""
    match_function_override: APIMatchFunctionOverride
    name: str
    """Name of the match pool."""
    platform_group_enabled: bool | None = None
    """Whether this pool enables platform grouping, restricting matches to players on the same platform group."""
    rule_set: str
    """Name of the rule set applied to this match pool."""
    session_template: str
    """Name of the session template used to create game sessions for matches in this pool."""
    ticket_expiration_seconds: int
    """Number of seconds before a matchmaking ticket expires. Defaults to 300."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "APIMatchPool":
        return cls(
            auto_accept_backfill_proposal=d.get("auto_accept_backfill_proposal"),
            backfill_proposal_expiration_seconds=d.get(
                "backfill_proposal_expiration_seconds"
            ),
            backfill_ticket_expiration_seconds=d.get(
                "backfill_ticket_expiration_seconds"
            ),
            best_latency_calculation_method=d.get("best_latency_calculation_method"),
            crossplay_disabled=d.get("crossplay_disabled"),
            match_function=d.get("match_function"),
            match_function_override=APIMatchFunctionOverride.from_dict(
                d["match_function_override"]
            )
            if d.get("match_function_override")
            else None,
            name=d.get("name"),
            platform_group_enabled=d.get("platform_group_enabled"),
            rule_set=d.get("rule_set"),
            session_template=d.get("session_template"),
            ticket_expiration_seconds=d.get("ticket_expiration_seconds"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.auto_accept_backfill_proposal is not None:
            out["auto_accept_backfill_proposal"] = self.auto_accept_backfill_proposal
        if self.backfill_proposal_expiration_seconds is not None:
            out[
                "backfill_proposal_expiration_seconds"
            ] = self.backfill_proposal_expiration_seconds
        if self.backfill_ticket_expiration_seconds is not None:
            out[
                "backfill_ticket_expiration_seconds"
            ] = self.backfill_ticket_expiration_seconds
        if self.best_latency_calculation_method is not None:
            out[
                "best_latency_calculation_method"
            ] = self.best_latency_calculation_method
        if self.crossplay_disabled is not None:
            out["crossplay_disabled"] = self.crossplay_disabled
        if self.match_function is not None:
            out["match_function"] = self.match_function
        if self.match_function_override is not None:
            out["match_function_override"] = self.match_function_override.to_dict()
        if self.name is not None:
            out["name"] = self.name
        if self.platform_group_enabled is not None:
            out["platform_group_enabled"] = self.platform_group_enabled
        if self.rule_set is not None:
            out["rule_set"] = self.rule_set
        if self.session_template is not None:
            out["session_template"] = self.session_template
        if self.ticket_expiration_seconds is not None:
            out["ticket_expiration_seconds"] = self.ticket_expiration_seconds
        return out
