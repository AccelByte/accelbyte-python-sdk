# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    ApimodelsConfigurationTemplateResponse,
    ApimodelsConfigurationTemplatesResponse,
    ApimodelsCreateConfigurationTemplateRequest,
    ApimodelsUpdateConfigurationTemplateRequest,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class AdminTemplatesResource:
    """Admin templates endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def create(
        self,
        *,
        body: ApimodelsCreateConfigurationTemplateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsConfigurationTemplateResponse]:
        """Creates a configuration template for parties and game sessions

        Create a configuration template for use across parties and game sessions.
        Session configuration mandatory :
        - name
        - joinability. supported values:
        - OPEN: user can join or rejoin the session without an invite
        - CLOSED: once the service creates a CLOSED session or updates joinability to CLOSED, member changes are not allowed and the service cancels remaining invites.
        - INVITE_ONLY: to join the session, the user must receive an invite or have a join code. When a user is kicked, leaves, or is rejected, they must receive a new invite to rejoin.
        - FRIENDS_OF_MEMBERS: only if a user is friend with at least one of the session members, they can join via code.
        - FRIENDS_OF_LEADER: only if a user is friend with the session leader, they can join via code.
        - FRIENDS_OF_FRIENDS: only friends of the leader OR friends of friends of the leader can join via code.
        - autoJoin: when enabled, players will automatically join the initial game session creation. Game session will not send any invite and players dont need to act upon it. default: false (disabled)
        - Type (example value : P2P, DS, NONE) if type empty, type defaults to NONE
        - MinPlayers (must greater or equal 0)
        - MaxPlayers (must greater than 0)
        - InviteTimeout (must greater or equal 0) if InviteTimeout equal 0 will be use default 60 seconds as the default
        - InactiveTimeout (must greater or equal 0) if InactiveTimeout equal 0 will be use default 60 seconds as the default
        - Persistent will only applies to session with type DS (example value true or false, default: false)
        - If Persistent True the session always active even DS removing or terminate and the session requests DS again until DS Ready or Busy.
        - To Stop Session Not request again to DS or want Delete Session can Delete Session using the Delete Game Session operation
        - If Persistent False the session will be inactive if all member left and DS terminate or removing
        - nativeSessionSetting:
        - XboxSessionTemplateName: the Xbox session template name used to define session join restrictions and max member count during native session sync.
        - XboxServiceConfigID: the XBox service configuration ID.
        - PSNServiceLabel: the PSN service label.
        - SessionTitle: the session title. In PSN, this will be used to define name of the session thats displayed on PlayStation system UI.
        - ShouldSync: to define whether the service needs to do session sync with native platform(s). Default: false (disabled).
        - PSNSupportedPlatforms: the PSN supported platforms. In PSN, if ShouldSync true and PSNSupportedPlatforms is empty, then PS5 will be set as default value.
        - PSNDisableSystemUIMenu: items whose operation from the PSN system software UI is to be disabled.
        - PSNBaseUrl this is for base URL PSN if not set will be default value https://s2s.sp-int.playstation.net. In a single namespace only 1 PSN Env that can be used. Multiple session template should refers to the same PSN Env as we have in IAM Service.
        - https://s2s.sp-int.playstation.net (DEV, need IP Whitelist)
        - https://s2s.prod-qa.playstation.net (QA Environment/PSN Certification)
        - https://s2s.np.playstation.net (Production)
        - localizedSessionName : for localized name and default language
        example value:
        'localizedSessionName':{
        'defaultLanguage' : 'en-US'
        'localizedText' :{
        'en-US' : 'title'
        }
        }
        - if the game client wants to enable push context to PSN, game client will need to store PSN_PUSH_CONTEXT_ID on the player attributes, otherwise Session service will try to populate from the session attributes or auto generate with random UUID if empty.
        - TieTeamsSessionLifetime (optional, default: false): If it is set to true, the lifetime of any partyId session inside teams attribute will be tied to the game session. Only applies when the teams partyId is game session.
        - DisableCodeGeneration (optional, default: false): If it is set to true, code will not be generated for party session automatically.
        - DSManualSetReady (optional, default: false): The DS need to call the specific operation to flag the DS for game session is ready to accept client connection.
        - EnableSecret (optional, default: false): if configuration template is created with TypeDS and EnableSecret is True, A secret will be created
        - LeaderElectionGracePeriod this is on second (optional, default:0) this is only use for party session, if value > 0 if leader disconnect will be wait until value reach and leader will be change after reach
        - ManualRejoin (optional, default: false): indicates if game client will handle manual rejoin upon websocket reconnection when enabled.
        - DisableResendInvite (optional, default: false): by default, the service will be sending invites until the user reacts to it. enabling this flag will prohibit the service to send reminder invites'.
        - appName (optional, default: empty string). Extend application name that uploaded to AccelByte extends deployment. The application is for custom/external DS management.
        - customURLGRPC (optional: default: empty string). Url for grpc server that server custom/external DS management. This value will be ignore when appName is filled. Value formatted as host:port. Example: yourdomain.com:9989
        - grpcSessionConfig (optional, default: empty object). Setting for grpc session extends. Session service will calls the grpc when any activity for the game sessions.
        - appName (required when customURL is empty) The extends app name that created and uploaded to AccelByte extends deployment.
        - customURL (required when appName is empty) The url for grpc server. Format is host:port. Example: mycustomdomain.com:9889. This will be ignore when appName is filled.
        - functionFlag (optional, default: -1) Flag to enable which function to calls when any event on the game sessions. The value is bitwise integer.
        - 0x1 is for created event. Event is sync, anything returned from the create event overrides the final game session.
        - 0x2 is for updated event. Event is async. Called when any update on the game session.
        - 0x4 is for deleted event. Event is async. Called when a game session is deleted.
        Example:
        - value 3: enable for created and updated
        - value 7: enable for created, updated, and deleted, etc
        - partyCodeGeneratorString (optional, default: 0123456789ABCDEFGHJKMNPQRSTVWXYZ)
        The code is generated by randomly selecting characters from the allowed set, with at least 6 characters long. Allowed characters:
        0123456789ABCDEFGHJKMNPQRSTVWXYZ (All digits 0–9 and uppercase letters A–Z, excluding I, L, O, and U).

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:CONFIGURATION [CREATE]

        Args:
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/configuration"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsConfigurationTemplateResponse.from_dict)

    async def list(
        self,
        *,
        limit: int | None = None,
        name: str | None = None,
        offset: int | None = None,
        order: str | None = None,
        order_by: str | None = None,
        namespace: str | None = None,
    ) -> Result[ApimodelsConfigurationTemplatesResponse]:
        """Retrieves configuration templates in the namespace

        Returns all configuration templates in the specified namespace. Use offset and limit parameters to paginate results.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:CONFIGURATION [READ]

        Args:
            namespace: Game namespace
            limit: Number of results to return
            name: Name of the configuration template to filter results by.
            offset: Number of results to skip for pagination
            order: Order of the result. Supported: desc (default), asc
            order_by: Order result by specific attribute. Supported: createdAt (default), updatedAt
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/configurations"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if limit is not None:
            builder = builder.with_query_param("limit", limit)
        if name is not None:
            builder = builder.with_query_param("name", name)
        if offset is not None:
            builder = builder.with_query_param("offset", offset)
        if order is not None:
            builder = builder.with_query_param("order", order)
        if order_by is not None:
            builder = builder.with_query_param("orderBy", order_by)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsConfigurationTemplatesResponse.from_dict)

    async def get(
        self,
        *,
        name: str,
        namespace: str | None = None,
    ) -> Result[ApimodelsConfigurationTemplateResponse]:
        """Retrieves a configuration template by name

        Returns the configuration template with the specified name.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:CONFIGURATION [READ]

        Args:
            name: Name of the configuration template to retrieve.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/configurations/{name}"
            )
            .with_bearer_token()
            .with_path_param("name", name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsConfigurationTemplateResponse.from_dict)

    async def update(
        self,
        *,
        name: str,
        body: ApimodelsUpdateConfigurationTemplateRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[ApimodelsConfigurationTemplateResponse]:
        """Updates the named configuration template

        Update the configuration template
        Session configuration mandatory :
        - name
        - joinability. supported values:
        - OPEN: user can join or rejoin the session without an invite
        - CLOSED: once the service creates a CLOSED session or updates joinability to CLOSED, member changes are not allowed and the service cancels remaining invites.
        - INVITE_ONLY: to join the session, the user must receive an invite or have a join code. When a user is kicked, leaves, or is rejected, they must receive a new invite to rejoin.
        - FRIENDS_OF_MEMBERS: only if a user is friend with at least one of the session members, they can join via code.
        - FRIENDS_OF_LEADER: only if a user is friend with the session leader, they can join via code.
        - FRIENDS_OF_FRIENDS: only friends of the leader OR friends of friends of the leader can join via code.
        - autoJoin: when enabled, players will automatically join the initial game session creation. Game session will not send any invite and players dont need to act upon it. default: false (disabled)
        - Type (example value : P2P, DS, NONE) if type empty, type defaults to NONE
        - MinPlayers (must greater or equal 0)
        - MaxPlayers (must greater than 0)
        - InviteTimeout (must greater or equal 0) if InviteTimeout equal 0 will be use default 60 seconds as the default
        - InactiveTimeout (must greater or equal 0) if InactiveTimeout equal 0 will be use default 60 seconds as the default
        - Persistent Flag only can use with type DS (example value true or false)
        - If Persistent True the session always active even DS removing or terminate and the session requests DS again until DS Ready or Busy.
        - To Stop Session Not request again to DS or want Delete Session can Delete Session using the Delete Game Session operation
        - If Persistent False the session will be inactive if all member left and DS terminate or removing
        - nativeSessionSetting:
        - XboxSessionTemplateName: the Xbox session template name used to define session join restrictions and max member count during native session sync.
        - XboxServiceConfigID: the XBox service configuration ID.
        - PSNServiceLabel: the PSN service label.
        - SessionTitle: the session title. In PSN, this will be used to define name of the session thats displayed on PlayStation system UI.
        - ShouldSync: to define whether the service needs to do session sync with native platform(s). Default: false (disabled).
        - PSNSupportedPlatforms: the PSN supported platforms. In PSN, if ShouldSync true and PSNSupportedPlatforms is empty, then PS5 will be set as default value.
        - PSNDisableSystemUIMenu: items whose operation from the PSN system software UI is to be disabled.
        - PSNBaseUrl this is for base URL PSN if not set will be default value https://s2s.sp-int.playstation.net. In a single namespace only 1 PSN Env that can be used. Multiple session template should refers to the same PSN Env as we have in IAM Service.
        - https://s2s.sp-int.playstation.net (DEV, need IP Whitelist)
        - https://s2s.prod-qa.playstation.net (QA Environment/PSN Certification)
        - https://s2s.np.playstation.net (Production)
        - localizedSessionName : for localized name and default language
        example value:
        'localizedSessionName':{
        'defaultLanguage' : 'en-US'
        'localizedText' :{
        'en-US' : 'title'
        }
        }
        - if the game client wants to enable push context to PSN, game client will need to store PSN_PUSH_CONTEXT_ID on the player attributes, otherwise Session service will try to populate from the session attributes or auto generate with random UUID if empty.
        - TieTeamsSessionLifetime: If it is set to true, the lifetime of any partyId session inside teams attribute will be tied to the game session. Only applies when the teams partyId is game session.
        - DisableCodeGeneration (optional, default: false): If it is set to true, code will not be generated for party session automatically.
        - DSManualSetReady (optional, default: false): The DS need to call the specific operation to flag the DS for game session is ready to accept client connection.
        - EnableSecret (optional, default: false): if configuration template is created with TypeDS and EnableSecret is True, A secret will be created.
        - ManualRejoin (optional, default: false): indicates if game client will handle manual rejoin upon websocket reconnection when enabled.
        - DisableResendInvite (optional, default: false): by default, the service will be sending invites until the user reacts to it. enabling this flag will prohibit the service to send reminder invites'.
        - appName (optional, default: empty string). Extend application name that uploaded to AccelByte extends deployment. The application is for custom/external DS management.
        - customURLGRPC (optional: default: empty string). Url for grpc server that server custom/external DS management. This value will be ignore when appName is filled. Value formatted as host:port. Example: yourdomain.com:9989
        - grpcSessionConfig (optional, default: empty object). Setting for grpc session extends. Session service will calls the grpc when any activity for the game sessions.
        - appName (required when customURL is empty) The extends app name that created and uploaded to AccelByte extends deployment.
        - customURL (required when appName is empty) The url for grpc server. Format is host:port. Example: mycustomdomain.com:9889. This will be ignore when appName is filled.
        - functionFlag (optional, default: -1) Flag to enable which function to calls when any event on the game sessions. The value is bitwise integer.
        - 0x1 is for created event. Event is sync, anything returned from the create event overrides the final game session.
        - 0x2 is for updated event. Event is async. Called when any update on the game session.
        - 0x4 is for deleted event. Event is async. Called when a game session is deleted.
        Example:
        - value 3: enable for created and updated
        - value 7: enable for created, updated, and deleted, etc
        - partyCodeGeneratorString (optional, default: 0123456789ABCDEFGHJKMNPQRSTVWXYZ)
        The code is generated by randomly selecting characters from the allowed set, with at least 6 characters long. Allowed characters:
        0123456789ABCDEFGHJKMNPQRSTVWXYZ (All digits 0–9 and uppercase letters A–Z, excluding I, L, O, and U).

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:CONFIGURATION [UPDATE]

        Args:
            name: Name of the configuration template to update.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .put(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/configurations/{name}"
            )
            .with_bearer_token()
            .with_path_param("name", name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, ApimodelsConfigurationTemplateResponse.from_dict)

    async def delete(
        self,
        *,
        name: str,
        namespace: str | None = None,
    ) -> Result[None]:
        """Deletes the named configuration template

        Permanently removes the named configuration template from the namespace.

        Required permission: ADMIN:NAMESPACE:{namespace}:SESSION:CONFIGURATION [DELETE]

        Args:
            name: Name of the configuration template to delete.
            namespace: Game namespace
        """
        builder = (
            self._sdk.raw()
            .delete(
                self._sdk.config.base_url()
                + "/session/v1/admin/namespaces/{namespace}/configurations/{name}"
            )
            .with_bearer_token()
            .with_path_param("name", name)
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)
