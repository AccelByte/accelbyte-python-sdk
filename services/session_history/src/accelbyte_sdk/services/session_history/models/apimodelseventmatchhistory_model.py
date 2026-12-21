# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsmatch_model import ModelsMatch


@dataclass(kw_only=True)
class ApimodelsEventMatchHistory:
    action: str
    match: ModelsMatch | None = None
    match_id: str
    matchpool: str
    namespace: str
    pod_name: str
    rule_set: str | None = None
    tick_id: str | None = None
    timestamp: str

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsEventMatchHistory":
        return cls(
            action=d.get("action"),
            match=ModelsMatch.from_dict(d["match"]) if d.get("match") else None,
            match_id=d.get("matchID"),
            matchpool=d.get("matchpool"),
            namespace=d.get("namespace"),
            pod_name=d.get("podName"),
            rule_set=d.get("ruleSet"),
            tick_id=d.get("tickID"),
            timestamp=d.get("timestamp"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.action is not None:
            out["action"] = self.action
        if self.match is not None:
            out["match"] = self.match.to_dict()
        if self.match_id is not None:
            out["matchID"] = self.match_id
        if self.matchpool is not None:
            out["matchpool"] = self.matchpool
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.pod_name is not None:
            out["podName"] = self.pod_name
        if self.rule_set is not None:
            out["ruleSet"] = self.rule_set
        if self.tick_id is not None:
            out["tickID"] = self.tick_id
        if self.timestamp is not None:
            out["timestamp"] = self.timestamp
        return out
