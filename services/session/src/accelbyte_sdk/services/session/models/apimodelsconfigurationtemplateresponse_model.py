# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .modelsasyncprocessdsrequest_model import ModelsAsyncProcessDSRequest
from .modelsextendconfiguration_model import ModelsExtendConfiguration
from .modelsnativesessionsetting_model import ModelsNativeSessionSetting


@dataclass(kw_only=True)
class ApimodelsConfigurationTemplateResponse:
    """Configuration template defining rules and settings for game sessions or parties."""

    psn_base_url: str | None = None
    """PlayStation Network base URL used for session synchronization."""
    psn_environment: str | None = None
    ams_claim_timeout_minutes: int | None = None
    """Timeout in minutes for claiming a dedicated server from AMS."""
    app_name: str | None = None
    """Name of the application associated with this configuration template."""
    async_process_ds_request: ModelsAsyncProcessDSRequest | None = None
    attributes: dict[str, Any] | None = None
    """Custom key-value attributes attached to sessions created from this template."""
    auto_join: bool | None = None
    """Whether invited players are automatically joined without requiring explicit acceptance. Defaults to false."""
    auto_leave_session: bool | None = None
    """Whether players are automatically removed from the session when they disconnect. Defaults to false."""
    client_version: str
    """Required client version to join sessions using this template."""
    created_at: str
    """Timestamp of configuration template creation. Format: ISO 8601 (RFC 3339)."""
    custom_urlgrpc: str | None = None
    """Custom gRPC URL for receiving session event callbacks."""
    deployment: str
    """DS deployment name used to provision dedicated servers for this template."""
    disable_code_generation: bool | None = None
    """Whether the system disables join code generation for sessions using this template. Defaults to false."""
    disable_resend_invite: bool | None = None
    """Whether the system suppresses automatic invite reminder notifications. Defaults to false."""
    ds_manual_set_ready: bool | None = None
    """Whether the DS must manually signal readiness before the session becomes available. Defaults to false."""
    ds_source: str | None = None
    """DS provider used to spin up dedicated servers. Valid values: DSMC, AMS, custom."""
    enable_secret: bool | None = None
    """Whether the service generates a shared secret for session authentication. Defaults to false."""
    fallback_claim_keys: list[str] | None = None
    """List of fallback claim keys used when the preferred DS claim attempt fails."""
    grpc_session_config: ModelsExtendConfiguration | None = None
    immutable_storage: bool | None = None
    """Whether session storage becomes read-only after the initial write. Defaults to false."""
    inactive_timeout: int
    """Seconds before the service drops a disconnected player from the session."""
    invite_timeout: int
    """Seconds a player has to respond to an invitation before it expires."""
    joinability: str
    """Controls who can join sessions using this template. Valid values: OPEN, INVITE_ONLY, CLOSED."""
    last: str
    """Cursor used to fetch the next page of results."""
    leader_election_grace_period: int | None = None
    """Seconds to wait before promoting a new leader after the current leader disconnects."""
    manual_rejoin: bool | None = None
    """Whether players must manually rejoin the session after a websocket reconnect. Defaults to false."""
    max_active_sessions: int | None = None
    """Concurrent active session cap per user under this template."""
    max_players: int
    """Player count cap for a session."""
    min_players: int
    """Player count required before requesting a dedicated server."""
    name: str
    """Unique name of the configuration template."""
    namespace: str
    """Game namespace the configuration template belongs to."""
    native_session_setting: ModelsNativeSessionSetting | None = None
    party_code_generator_string: str | None = None
    """Character set used when generating party join codes."""
    party_code_length: int | None = None
    """Length of generated party join codes."""
    persistent: bool
    """Whether the session persists after all players leave. Defaults to false."""
    preferred_claim_keys: list[str] | None = None
    """List of preferred claim keys used when requesting a dedicated server."""
    requested_regions: list[str] | None = None
    """List of preferred regions for dedicated server deployment."""
    text_chat: bool
    """Whether text chat is active for sessions using this template. Defaults to false."""
    text_chat_mode: str | None = None
    """Text chat scope for sessions using this template. Valid values: GLOBAL, NAMESPACE, SESSION."""
    tie_teams_session_lifetime: bool | None = None
    """Whether the session ends automatically when team membership constraints are no longer satisfied. Defaults to false."""
    ttl_hours: int | None = None
    """Session lifetime in hours before expiry. Max: 168."""
    type_: str
    """Session type that determines how players connect. Valid values: NONE, P2P, DS."""
    updated_at: str
    """Timestamp when the configuration template was last updated. Format: ISO 8601 (RFC 3339)."""

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> "ApimodelsConfigurationTemplateResponse":
        return cls(
            psn_base_url=d.get("PSNBaseUrl"),
            psn_environment=d.get("PSNEnvironment"),
            ams_claim_timeout_minutes=d.get("amsClaimTimeoutMinutes"),
            app_name=d.get("appName"),
            async_process_ds_request=ModelsAsyncProcessDSRequest.from_dict(
                d["asyncProcessDSRequest"]
            )
            if d.get("asyncProcessDSRequest")
            else None,
            attributes=d.get("attributes"),
            auto_join=d.get("autoJoin"),
            auto_leave_session=d.get("autoLeaveSession"),
            client_version=d.get("clientVersion"),
            created_at=d.get("createdAt"),
            custom_urlgrpc=d.get("customURLGRPC"),
            deployment=d.get("deployment"),
            disable_code_generation=d.get("disableCodeGeneration"),
            disable_resend_invite=d.get("disableResendInvite"),
            ds_manual_set_ready=d.get("dsManualSetReady"),
            ds_source=d.get("dsSource"),
            enable_secret=d.get("enableSecret"),
            fallback_claim_keys=d.get("fallbackClaimKeys", []),
            grpc_session_config=ModelsExtendConfiguration.from_dict(
                d["grpcSessionConfig"]
            )
            if d.get("grpcSessionConfig")
            else None,
            immutable_storage=d.get("immutableStorage"),
            inactive_timeout=d.get("inactiveTimeout"),
            invite_timeout=d.get("inviteTimeout"),
            joinability=d.get("joinability"),
            last=d.get("last"),
            leader_election_grace_period=d.get("leaderElectionGracePeriod"),
            manual_rejoin=d.get("manualRejoin"),
            max_active_sessions=d.get("maxActiveSessions"),
            max_players=d.get("maxPlayers"),
            min_players=d.get("minPlayers"),
            name=d.get("name"),
            namespace=d.get("namespace"),
            native_session_setting=ModelsNativeSessionSetting.from_dict(
                d["nativeSessionSetting"]
            )
            if d.get("nativeSessionSetting")
            else None,
            party_code_generator_string=d.get("partyCodeGeneratorString"),
            party_code_length=d.get("partyCodeLength"),
            persistent=d.get("persistent"),
            preferred_claim_keys=d.get("preferredClaimKeys", []),
            requested_regions=d.get("requestedRegions", []),
            text_chat=d.get("textChat"),
            text_chat_mode=d.get("textChatMode"),
            tie_teams_session_lifetime=d.get("tieTeamsSessionLifetime"),
            ttl_hours=d.get("ttlHours"),
            type_=d.get("type"),
            updated_at=d.get("updatedAt"),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.psn_base_url is not None:
            out["PSNBaseUrl"] = self.psn_base_url
        if self.psn_environment is not None:
            out["PSNEnvironment"] = self.psn_environment
        if self.ams_claim_timeout_minutes is not None:
            out["amsClaimTimeoutMinutes"] = self.ams_claim_timeout_minutes
        if self.app_name is not None:
            out["appName"] = self.app_name
        if self.async_process_ds_request is not None:
            out["asyncProcessDSRequest"] = self.async_process_ds_request.to_dict()
        if self.attributes is not None:
            out["attributes"] = self.attributes
        if self.auto_join is not None:
            out["autoJoin"] = self.auto_join
        if self.auto_leave_session is not None:
            out["autoLeaveSession"] = self.auto_leave_session
        if self.client_version is not None:
            out["clientVersion"] = self.client_version
        if self.created_at is not None:
            out["createdAt"] = self.created_at
        if self.custom_urlgrpc is not None:
            out["customURLGRPC"] = self.custom_urlgrpc
        if self.deployment is not None:
            out["deployment"] = self.deployment
        if self.disable_code_generation is not None:
            out["disableCodeGeneration"] = self.disable_code_generation
        if self.disable_resend_invite is not None:
            out["disableResendInvite"] = self.disable_resend_invite
        if self.ds_manual_set_ready is not None:
            out["dsManualSetReady"] = self.ds_manual_set_ready
        if self.ds_source is not None:
            out["dsSource"] = self.ds_source
        if self.enable_secret is not None:
            out["enableSecret"] = self.enable_secret
        if self.fallback_claim_keys is not None:
            out["fallbackClaimKeys"] = self.fallback_claim_keys
        if self.grpc_session_config is not None:
            out["grpcSessionConfig"] = self.grpc_session_config.to_dict()
        if self.immutable_storage is not None:
            out["immutableStorage"] = self.immutable_storage
        if self.inactive_timeout is not None:
            out["inactiveTimeout"] = self.inactive_timeout
        if self.invite_timeout is not None:
            out["inviteTimeout"] = self.invite_timeout
        if self.joinability is not None:
            out["joinability"] = self.joinability
        if self.last is not None:
            out["last"] = self.last
        if self.leader_election_grace_period is not None:
            out["leaderElectionGracePeriod"] = self.leader_election_grace_period
        if self.manual_rejoin is not None:
            out["manualRejoin"] = self.manual_rejoin
        if self.max_active_sessions is not None:
            out["maxActiveSessions"] = self.max_active_sessions
        if self.max_players is not None:
            out["maxPlayers"] = self.max_players
        if self.min_players is not None:
            out["minPlayers"] = self.min_players
        if self.name is not None:
            out["name"] = self.name
        if self.namespace is not None:
            out["namespace"] = self.namespace
        if self.native_session_setting is not None:
            out["nativeSessionSetting"] = self.native_session_setting.to_dict()
        if self.party_code_generator_string is not None:
            out["partyCodeGeneratorString"] = self.party_code_generator_string
        if self.party_code_length is not None:
            out["partyCodeLength"] = self.party_code_length
        if self.persistent is not None:
            out["persistent"] = self.persistent
        if self.preferred_claim_keys is not None:
            out["preferredClaimKeys"] = self.preferred_claim_keys
        if self.requested_regions is not None:
            out["requestedRegions"] = self.requested_regions
        if self.text_chat is not None:
            out["textChat"] = self.text_chat
        if self.text_chat_mode is not None:
            out["textChatMode"] = self.text_chat_mode
        if self.tie_teams_session_lifetime is not None:
            out["tieTeamsSessionLifetime"] = self.tie_teams_session_lifetime
        if self.ttl_hours is not None:
            out["ttlHours"] = self.ttl_hours
        if self.type_ is not None:
            out["type"] = self.type_
        if self.updated_at is not None:
            out["updatedAt"] = self.updated_at
        return out
