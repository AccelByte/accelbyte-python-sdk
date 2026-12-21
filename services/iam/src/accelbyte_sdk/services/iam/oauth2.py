# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations

import warnings
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any

from accelbyte_sdk.core.types.result import Result

from ._helpers import parse, send, to_json
from .models import (
    OauthapiRevocationList,
    OauthcommonASMetadataResponse,
    OauthcommonJWKSet,
    OauthmodelClientRegisterResponse,
    OauthmodelClientRegistrationRequest,
    OauthmodelConsentDetailsResponse,
    OauthmodelCountryLocationResponse,
    OauthmodelLoginQueueTicketResponse,
    OauthmodelOneTimeLinkingCodeResponse,
    OauthmodelOneTimeLinkingCodeValidationResponse,
    OauthmodelPlatformTokenRefreshResponse,
    OauthmodelTargetTokenCodeResponse,
    OauthmodelTokenIntrospectResponse,
    OauthmodelTokenResponse,
    OauthmodelTokenResponseV1,
    OauthmodelTokenThirdPartyResponse,
    OauthmodelTokenWithDeviceCookieResponse,
)

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class Oauth2Resource:
    """Public oauth2 endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_authorization_server_metadata_by_namespace(
        self,
        *,
        namespace: str | None = None,
    ) -> Result[OauthcommonASMetadataResponse]:
        """OAuth Authorization Server Metadata

        Implements RFC 8414((https://datatracker.ietf.org/doc/html/rfc8414)), providing a standardized mechanism for OAuth 2.0 clients to discover authorization server metadata. Clients can retrieve detailed information about server capabilities, supported grant types, cryptographic algorithms, and API locations without manual configuration.
        ### Key Features:
                Dynamic Discovery: Clients automatically discover server capabilities
                Standard Compliance: Implements RFC 8414 OAuth 2.0 Authorization Server Metadata
                Security Information: Provides details about supported security features
                API Discovery: Returns URLs for all OAuth APIs (authorization, token, revocation, etc.)
        ### Request:
                Method: GET
                Path: &#39;/.well-known/oauth-authorization-server/{namespace}&#39;
                Headers: Accept: application/json
        ### Response:
        Returns a JSON object containing comprehensive metadata about the OAuth authorization server configuration.

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/.well-known/oauth-authorization-server/{namespace}"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthcommonASMetadataResponse.from_dict)

    async def authenticate(
        self,
        *,
        password: str,
        request_id: str,
        user_name: str,
        client_id: str | None = None,
        extend_exp: bool | None = None,
        redirect_uri: str | None = None,
    ) -> Result[None]:
        """Authenticates a user account

        Authenticates a user account by validating email or username and password.
        Deactivated or login-banned users cannot log in.
        Specify Redirect URI and Client ID as a pair; the service uses them to redirect to the specified URI only when the `requestId` expires.

        ## Device Cookie Validation

        Device Cookie protects the user account from brute force login attacks, [more detail from OWASP](https://owasp.org/www-community/Slow_Down_Online_Guessing_Attacks_with_Device_Cookies).
        Reads device cookie from cookie **auth-trust-id**. When no device cookie is present, generates a new one and sets it as a cookie on successful authentication.

        Args:
            client_id: OAuth client ID of the application.
            extend_exp: Whether to extend the refresh token lifetime.
            redirect_uri: URI to redirect to after successful authentication.
            password: Account password
            request_id: OAuth authorization request ID from the login flow.
            user_name: Account username
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/authenticate")
            .with_basic_auth()
        )
        form: dict[str, Any] = {
            "password": password,
            "request_id": request_id,
            "user_name": user_name,
        }
        if client_id is not None:
            form["client_id"] = client_id
        if extend_exp is not None:
            form["extend_exp"] = extend_exp
        if redirect_uri is not None:
            form["redirect_uri"] = redirect_uri
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def authenticate_with_link_v3(
        self,
        *,
        client_id: str,
        linking_token: str,
        password: str,
        username: str,
        extend_exp: bool | None = None,
    ) -> Result[OauthmodelTokenResponse]:
        """Authenticates a user and links a platform account

        Authenticates a user account and links a platform account.
        It validates user's email / username and password.
        When 2FA is enabled, invoke `/mfa/verify` using the **mfa_token** from this operation's response.

        ## Device Cookie Validation

        Device Cookie protects the user account from brute force login attacks, [more detail from OWASP](https://owasp.org/www-community/Slow_Down_Online_Guessing_Attacks_with_Device_Cookies).
        Reads device cookie from cookie **auth-trust-id**. When no device cookie exists, the service generates a new one and sets it as a cookie on successful authentication.

        Args:
            extend_exp: Whether to extend the refresh token lifetime.
            client_id: OAuth client ID of the application.
            linking_token: Platform linking Token
            password: Account password
            username: Account username
        """
        warnings.warn(
            "authenticate_with_link_v3 is deprecated: use authenticate_with_link() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/authenticateWithLink")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "client_id": client_id,
            "linkingToken": linking_token,
            "password": password,
            "username": username,
        }
        if extend_exp is not None:
            form["extend_exp"] = extend_exp
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenResponse.from_dict)

    async def authenticate_with_link_forward(
        self,
        *,
        client_id: str,
        linking_token: str,
        password: str,
        username: str,
        extend_exp: bool | None = None,
    ) -> Result[None]:
        """Authenticates a user and links a platform account with a redirect response

        Authenticates a user account and links a platform account, returning a forward redirect response.
        It validates user's email / username and password.
        When 2FA is enabled, invoke `/mfa/verify` using the **mfa_token** from this operation's response.

        ## Device Cookie Validation

        Device Cookie protects the user account from brute force login attacks, [more detail from OWASP](https://owasp.org/www-community/Slow_Down_Online_Guessing_Attacks_with_Device_Cookies).
        Reads device cookie from cookie **auth-trust-id**. When no device cookie exists, the service generates a new one and sets it as a cookie on successful authentication.

        Args:
            extend_exp: Whether to extend the refresh token lifetime.
            client_id: OAuth client ID of the application.
            linking_token: Platform linking Token
            password: Account password
            username: Account username
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/authenticateWithLink/forward")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "client_id": client_id,
            "linkingToken": linking_token,
            "password": password,
            "username": username,
        }
        if extend_exp is not None:
            form["extend_exp"] = extend_exp
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def generate_token_for_headless_account_v3(
        self,
        *,
        linking_token: str,
        additional_data: str | None = None,
        extend_exp: bool | None = None,
    ) -> Result[OauthmodelTokenResponse]:
        """Creates a headless account and returns a token

        Creates a headless account after third-party platform authentication, and returns a token.
        The `linkingToken` comes from '/platforms/{platformId}/token' when the third-party platform account is not yet linked to a Justice account.

        Args:
            additional_data: Supplemental metadata sent with the login success event.
            extend_exp: Whether to extend the refresh token lifetime.
            linking_token: Platform linking Token
        """
        warnings.warn(
            "generate_token_for_headless_account_v3 is deprecated: use generate_token_for_headless_account() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/headless/token")
            .with_basic_auth()
        )
        form: dict[str, Any] = {
            "linkingToken": linking_token,
        }
        if additional_data is not None:
            form["additionalData"] = additional_data
        if extend_exp is not None:
            form["extend_exp"] = extend_exp
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenResponse.from_dict)

    async def request_one_time_linking_code(
        self,
        *,
        platform_id: str,
        redirect_uri: str | None = None,
        state: str | None = None,
    ) -> Result[OauthmodelOneTimeLinkingCodeResponse]:
        """Generates a one-time account linking code

        Generates an 8-character one-time code for a headless account to link or upgrade to a full account.
        Should specify the target platform id and current user should already linked to this platform.
        Current user should be a headless account.
        ## Supported platforms:
        - **steam**
        - **steamopenid**
        - **facebook**
        - **google**
        - **googleplaygames**
        - **oculus**
        - **twitch**
        - **discord**
        - **android**
        - **ios**
        - **apple**
        - **device**
        - **justice**
        - **epicgames**
        - **ps4**
        - **ps5**
        - **nintendo**
        - **awscognito**
        - **live**
        - **xblweb**
        - **netflix**
        - **snapchat**

        Args:
            redirect_uri: URI to redirect to after the linking flow completes.
            state: Opaque value to maintain state between the request and the callback.
            platform_id: Third-party platform identifier
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/link/code/request")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "platformId": platform_id,
        }
        if redirect_uri is not None:
            form["redirectUri"] = redirect_uri
        if state is not None:
            form["state"] = state
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelOneTimeLinkingCodeResponse.from_dict)

    async def validate_one_time_linking_code(
        self,
        *,
        one_time_link_code: str,
    ) -> Result[OauthmodelOneTimeLinkingCodeValidationResponse]:
        """Validates a one-time account linking code

        Validates a one-time account linking code.

        Args:
            one_time_link_code: One time linking code
        """
        builder = self._sdk.raw().post(
            self._sdk.config.base_url() + "/iam/v3/link/code/validate"
        )
        form: dict[str, Any] = {
            "oneTimeLinkCode": one_time_link_code,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(
            response.ok, OauthmodelOneTimeLinkingCodeValidationResponse.from_dict
        )

    async def exchange_token_with_linking_code(
        self,
        *,
        client_id: str,
        one_time_link_code: str,
        additional_data: str | None = None,
        is_transient: bool | None = None,
    ) -> Result[OauthmodelTokenResponse]:
        """Issues a user token for a one-time linking code

        Generates a user token by exchanging a one-time account linking code.
        It requires a code generated by `/iam/v3/link/code/request` or `/iam/v3/public/users/me/link/forward`.

        Supports creating a transient token using the **isTransient** parameter:
        **isTransient=true** generates a transient token with a short lifetime and no refresh token.
        **isTransient=false** consumes the one-time code and generates the access token with a refresh token.

        Args:
            additional_data: Supplemental metadata sent with the login success event.
            is_transient: Will produce transient token
            client_id: OAuth client ID of the application.
            one_time_link_code: One time linking code
        """
        builder = self._sdk.raw().post(
            self._sdk.config.base_url() + "/iam/v3/link/token/exchange"
        )
        form: dict[str, Any] = {
            "client_id": client_id,
            "oneTimeLinkCode": one_time_link_code,
        }
        if additional_data is not None:
            form["additionalData"] = additional_data
        if is_transient is not None:
            form["isTransient"] = is_transient
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenResponse.from_dict)

    async def get_country_location(self) -> Result[OauthmodelCountryLocationResponse]:
        """Retrieves the country based on request location

        Retrieves the country location based on the request IP address.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/location/country")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelCountryLocationResponse.from_dict)

    async def logout(self) -> Result[None]:
        """Logs out the current user

        Removes the **access_token** and **refresh_token** from cookies.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/logout")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def request_token_exchange_code(
        self,
        *,
        client_id: str,
        code_challenge: str | None = None,
        code_challenge_method: str | None = None,
        namespace: str | None = None,
    ) -> Result[OauthmodelTargetTokenCodeResponse]:
        """Requests a code for cross-namespace token exchange

        Requests a code to exchange for a new token in a different namespace.
        The target new token's `clientId` must differ from the current one.
        Set the path namespace to the target namespace.
        Client ID should match the target namespace.

        The code in the response can be exchanged at `/iam/v3/token/exchange`.

        Args:
            namespace: Game namespace
            code_challenge: Value generated by transforming code verifier using code challenge method.
            code_challenge_method: Method used to transform the code verifier into the code challenge. Valid values: plain, S256.
            client_id: Client ID for target namespace
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/namespace/{namespace}/token/request"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
        )
        if code_challenge is not None:
            builder = builder.with_query_param("code_challenge", code_challenge)
        if code_challenge_method is not None:
            builder = builder.with_query_param(
                "code_challenge_method", code_challenge_method
            )
        form: dict[str, Any] = {
            "client_id": client_id,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTargetTokenCodeResponse.from_dict)

    async def authorize(
        self,
        *,
        client_id: str,
        response_type: str,
        blocked_platform_id: str | None = None,
        code_challenge: str | None = None,
        code_challenge_method: str | None = None,
        create_headless: bool | None = None,
        issuer_namespace: str | None = None,
        login_web_based: bool | None = None,
        nonce: str | None = None,
        one_time_link_code: str | None = None,
        redirect_uri: str | None = None,
        scope: str | None = None,
        state: str | None = None,
        target_auth_page: str | None = None,
        use_redirect_uri_as_login_url_when_locked: bool | None = None,
    ) -> Result[None]:
        """Starts the OAuth 2.0 authorization flow

        Initializes the OAuth 2.0 authorization code flow.
        Stores the authorization request and redirects to the login page with the authorization request ID.
        The user authenticates on the login page; on success, the authorization server redirects them back to the requesting client with an authorization code on success.

        Only the authorization code flow is supported; the implicit flow is not supported.
        - **Authorize success**:
        redirects to login page with the following information: ?request_id={authorization_request_id}
        - **Authorize failure**:
        redirects to the given redirect URI with the following information:
        ?error={error_code}&error_description={error description}

        For public clients, fill **code_challenge** to prevent authorization code interception attacks.
        See the RFC for Proof Key for Code Exchange (PKCE): https://datatracker.ietf.org/doc/html/rfc7636

        Error codes based on the specification:
        - invalid_request: The request is missing a required parameter,
        includes an invalid parameter value, includes a parameter more than once, or is otherwise malformed.
        - server_error:
        The authorization server encountered an unexpected condition that prevented it from fulfilling the request.
        - unauthorized_client: The client is not authorized to request a token using this method.
        - access_denied: The resource owner or authorization server denied the request.
        - invalid_scope: The requested scope is invalid, unknown, or malformed.
        - unsupported_response_type: The authorization server does not support obtaining a token using this method.
        - temporarily_unavailable: The authorization server is currently unable to handle the request
        due to a temporary overloading or maintenance of the server.
        See the RFC for more information about the authorization code flow: https://tools.ietf.org/html/rfc6749#section-4.1

        Args:
            blocked_platform_id: Platform ID to block from the login page, such as the platform used to generate a one-time link.
            code_challenge: Value generated by transforming code verifier using code challenge method. Mandatory for public client.
            code_challenge_method: Method used to transform the code verifier into the code challenge. Valid values: plain, S256.
            create_headless: If create new headless account when login by new third platform user
            issuer_namespace: Opt-in to the per-namespace issuer. Must equal the client's namespace. When set, the RFC 9207 'iss' parameter on the authorization response and the 'iss' claim of every token in the grant chain carry the namespaced issuer ({baseUri}/{namespace}) instead of the base URI. Embedded in the authorization_endpoint advertised by the namespaced OAuth AS metadata; not intended to be set manually.
            login_web_based: If need use new login web based OAuth flow
            nonce: The nonce parameter complies with the OIDC standard documentation: https://openid.net/specs/openid-connect-core-1_0.html#AuthRequest
            one_time_link_code: One-time link code for a headless account to link. Obtained from /iam/v3/link/code/request.
            redirect_uri: URI to redirect to after authentication. Required when the client has more than one registered redirect URI.
            scope: Requested access scopes, separated by whitespace.
            state: Random value for preventing cross-site request forgery used by client.
            target_auth_page: Custom query to tell authorization web which page to present to user
            use_redirect_uri_as_login_url_when_locked: Use Redirect URI as the Login URL after resetting password when got locked
            client_id: Registered client ID
            response_type: Supported response type : 'code'
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/oauth/authorize")
            .with_basic_auth()
        )
        if blocked_platform_id is not None:
            builder = builder.with_query_param("blockedPlatformId", blocked_platform_id)
        if code_challenge is not None:
            builder = builder.with_query_param("code_challenge", code_challenge)
        if code_challenge_method is not None:
            builder = builder.with_query_param(
                "code_challenge_method", code_challenge_method
            )
        if create_headless is not None:
            builder = builder.with_query_param("createHeadless", create_headless)
        if issuer_namespace is not None:
            builder = builder.with_query_param("issuerNamespace", issuer_namespace)
        if login_web_based is not None:
            builder = builder.with_query_param("loginWebBased", login_web_based)
        if nonce is not None:
            builder = builder.with_query_param("nonce", nonce)
        if one_time_link_code is not None:
            builder = builder.with_query_param("oneTimeLinkCode", one_time_link_code)
        if redirect_uri is not None:
            builder = builder.with_query_param("redirect_uri", redirect_uri)
        if scope is not None:
            builder = builder.with_query_param("scope", scope)
        if state is not None:
            builder = builder.with_query_param("state", state)
        if target_auth_page is not None:
            builder = builder.with_query_param("target_auth_page", target_auth_page)
        if use_redirect_uri_as_login_url_when_locked is not None:
            builder = builder.with_query_param(
                "useRedirectUriAsLoginUrlWhenLocked",
                use_redirect_uri_as_login_url_when_locked,
            )
        builder = builder.with_query_param("client_id", client_id)
        builder = builder.with_query_param("response_type", response_type)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def get_consent_details(
        self,
        *,
        request_id: str,
    ) -> Result[OauthmodelConsentDetailsResponse]:
        """OAuth2 consent details API

        Returns the details the consent page renders for an authorization awaiting user consent:
        the client&#39;s hostname (primary identity), display name (untrusted), and requested scopes.
        The request_id is the one issued by the authorize endpoint; the authorization must have been
        parked for consent by a completed login.

        Args:
            request_id: Authorization request id awaiting consent
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/oauth/consent")
            .with_bearer_token()
        )
        builder = builder.with_query_param("request_id", request_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelConsentDetailsResponse.from_dict)

    async def submit_consent(
        self,
        *,
        decision: str,
        request_id: str,
    ) -> Result[None]:
        """OAuth2 consent decision API

        Records the user&#39;s approve/deny decision for an authorization awaiting consent.
        On accept: the grant is persisted for future authorizations (per user and client, covering the
        requested scopes) and the flow resumes — the response redirects to the client&#39;s redirect_uri
        carrying the authorization code. On deny: the response redirects to the client&#39;s redirect_uri
        with error=access_denied (RFC 6749 section 4.1.2.1).

        Args:
            decision: accept or deny
            request_id: Authorization request id awaiting consent
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/oauth/consent")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "decision": decision,
            "request_id": request_id,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def check_token(
        self,
        *,
        token: str,
    ) -> Result[OauthmodelTokenIntrospectResponse]:
        """Returns information about an access token

        Returns information about an access token for validation by resource servers.

        Args:
            token: Access Token / Refresh Token
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/oauth/introspect")
            .with_basic_auth()
        )
        form: dict[str, Any] = {
            "token": token,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenIntrospectResponse.from_dict)

    async def get_jwks(self) -> Result[OauthcommonJWKSet]:
        """Retrieves the JSON Web Key Set for JWT verification

        Serves the public key set for verifying JWT access tokens.
        When a client application wants to verify a JWT token, it needs to get the 'kid' value found in the JWT token header and use it
        to look up the corresponding public key from a set returned by this operation. The client application can then use that public key to verify the JWT.
        A client application might cache the keys so it doesn't need to make a request each time it verifies a JWT token. When the cache does not contain a key with the matching 'kid', the application should refresh the keys by calling this operation again.
        See the RFC for more information about JWK (JSON Web Key): https://tools.ietf.org/html/rfc7517
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/oauth/jwks")
            .with_bearer_token()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthcommonJWKSet.from_dict)

    async def send_mfa_code(
        self,
        *,
        client_id: str,
        factor: str,
        mfa_token: str,
    ) -> Result[None]:
        """Sends a two-factor authentication code

        Sends a two-factor authentication code to the user.

        Args:
            client_id: OAuth client ID
            factor: 2FA method to use for sending the code. Valid values: authenticator, backupCode, email.
            mfa_token: MFA token from the authentication step.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/oauth/mfa/code")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "clientId": client_id,
            "factor": factor,
            "mfaToken": mfa_token,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def change_mfa_method(
        self,
        *,
        factor: str,
        mfa_token: str,
    ) -> Result[None]:
        """Updates the active 2FA method

        Changes the active 2FA method for the user. Only enabled methods are valid.
        Supported methods:
        - authenticator
        - `backupCode`
        - email

        Args:
            factor: 2FA method to set as active. Valid values: authenticator, backupCode, email.
            mfa_token: MFA token from the authentication step.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/oauth/mfa/factor/change")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "factor": factor,
            "mfaToken": mfa_token,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def verify_mfa_code_v3(
        self,
        *,
        code: str,
        factor: str,
        mfa_token: str,
        remember_device: bool,
    ) -> Result[OauthmodelTokenResponse]:
        """Verifies a 2FA code

        Verifies a 2FA code.
        ## 2FA remember device
        To remember device for 2FA, should provide cookie: device_token or header: Device-Token

        Args:
            code: 2FA verification code.
            factor: 2FA method used to generate the code. Valid values: authenticator, backupCode, email.
            mfa_token: MFA token from the authentication step.
            remember_device: Whether to remember this device for future 2FA logins.
        """
        warnings.warn(
            "verify_mfa_code_v3 is deprecated: use verify_mfa_code() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/oauth/mfa/verify")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "code": code,
            "factor": factor,
            "mfaToken": mfa_token,
            "rememberDevice": remember_device,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenResponse.from_dict)

    async def verify_mfa_code_forward(
        self,
        *,
        client_id: str,
        code: str,
        factor: str,
        mfa_token: str,
        default_factor: str | None = None,
        factors: str | None = None,
        remember_device: bool | None = None,
    ) -> Result[None]:
        """Verifies a 2FA code with redirect on result

        Forward version of /mfa/verify that redirects on error or forwards on success.
        If there is any error, redirects to the login page with error details. If successful, forwards to the auth redirect URL.
        Verifies a 2FA code.
        ## 2FA remember device
        To remember device for 2FA, provide cookie: device_token or header: Device-Token

        Args:
            default_factor: Default 2FA method for the user.
            factors: Enabled 2FA methods available to the user.
            remember_device: Whether to remember this device for future 2FA logins.
            client_id: OAuth client ID
            code: 2FA verification code.
            factor: 2FA method used to generate the code. Valid values: authenticator, backupCode, email.
            mfa_token: MFA token from the authentication step.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/oauth/mfa/verify/forward")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "clientId": client_id,
            "code": code,
            "factor": factor,
            "mfaToken": mfa_token,
        }
        if default_factor is not None:
            form["defaultFactor"] = default_factor
        if factors is not None:
            form["factors"] = factors
        if remember_device is not None:
            form["rememberDevice"] = remember_device
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def register_dynamic_client_by_namespace(
        self,
        *,
        body: OauthmodelClientRegistrationRequest | dict[str, Any],
        namespace: str | None = None,
    ) -> Result[OauthmodelClientRegisterResponse]:
        """[Dynamic client register] Register Client

        Implements OAuth 2.0 Dynamic Client Registration Management Protocol as defined in RFC 7591.

        Enables public users to register with an authorization server, obtaining an OAuth client dynamically without manual intervention.

        📋 Standards Compliance: This API fully conforms to RFC 7591 specifications for OAuth 2.0 Dynamic Client Registration.

        ⚠️ Security Notice: Protected by IP-based rate limiting to prevent abuse while maintaining RFC 7591 compliance.

        Args:
            namespace: Accepts alphanumeric, with hyphens allowed between segments
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/oauth/namespace/{namespace}/register"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_json_body(to_json(body))
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelClientRegisterResponse.from_dict)

    async def get_platform_token(
        self,
        *,
        platform_id: str,
        user_id: str,
        namespace: str | None = None,
    ) -> Result[OauthmodelTokenThirdPartyResponse]:
        """Retrieves a third-party platform token for a user

        Retrieves the third-party platform token for a user authenticated via that platform.
        If the user has not linked the requested platform in the game namespace, retrieves the token from the publisher namespace instead.
        Passing a platform group name or any of its members returns the same access token, usable across all platform members.

        The third-party platforms and platform groups covered:
        - (psn) ps4web
        - (psn) ps4
        - (psn) ps5
        - epicgames
        - twitch
        - awscognito
        - amazon
        - `eaorigin`
        - snapchat
        - twitch
        - live

        **Authentication:**
        The _**userId**_ parameter must match the one in the access token.

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            user_id: AccelByte user ID
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/oauth/namespaces/{namespace}/users/{userId}/platforms/{platformId}/platformToken"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_path_param("userId", user_id)
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenThirdPartyResponse.from_dict)

    async def authorize_platform(
        self,
        *,
        platform_id: str,
        request_id: str,
        client_id: str | None = None,
        redirect_uri: str | None = None,
    ) -> Result[None]:
        """Generates a URL to request an auth code from a third-party platform

        Generates a URL to request an authorization code from a third-party platform.
        ## Supported platforms:
        - **`steamopenid`** Redirects to the Steam login page, then redirects back to the platform authentication callback after successfully authenticating the Steam user.
        - **xblweb** Redirects to the Xbox login page, then redirects back to the platform authentication callback after successfully authenticating the Xbox user.
        - **ps4web** Redirects to the PSN login page, then redirects back to the platform authentication callback after successfully authenticating the PSN user.
        - **epicgames** Redirects to the Epic Games OAuth login page, then redirects to the platform authentication callback after successfully authenticating the Epic Games credential.
        - **twitch** Redirects to the Twitch login page, then redirects back to the platform authentication callback after successfully authenticating the Twitch user.
        - **azure** Redirects to the Azure login page, then redirects back to the platform authentication (SAML) callback after successfully authenticating the Azure user.
        - **facebook** Redirects to the Facebook login page, then redirects back to the platform authentication callback after successfully authenticating the Facebook user.
        - **google** Redirects to the Google login page, then redirects back to the platform authentication callback after successfully authenticating the Google user.
        - **snapchat** Redirects to the Snapchat login page, then redirects back to the platform authentication callback after successfully authenticating the Snapchat user.
        - **discord** Redirects to the Discord login page, then redirects back to the platform authentication callback after successfully authenticating the Discord user.
        - **amazon** Redirects to the Amazon login page, then redirects back to the platform authentication callback after successfully authenticating the Amazon user.
        - **oculusweb** Redirects to the Oculus login page, then redirects to the Login Website after successfully authenticating the Oculus user.

        Args:
            platform_id: Third-party platform identifier
            client_id: OAuth client ID of the application.
            redirect_uri: URI to redirect to after authorization.
            request_id: Authorization request ID returned by the OAuth authorization flow.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/oauth/platforms/{platformId}/authorize"
            )
            .with_bearer_token()
            .with_path_param("platformId", platform_id)
        )
        if client_id is not None:
            builder = builder.with_query_param("client_id", client_id)
        if redirect_uri is not None:
            builder = builder.with_query_param("redirect_uri", redirect_uri)
        builder = builder.with_query_param("request_id", request_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def grant_by_platform_v3(
        self,
        *,
        platform_id: str,
        additional_data: str | None = None,
        app_id: str | None = None,
        client_id: str | None = None,
        code_verifier: str | None = None,
        create_headless: bool | None = None,
        device_id: str | None = None,
        mac_address: str | None = None,
        platform_token: str | None = None,
        redirect_uri: str | None = None,
        service_label: float | None = None,
        skip_set_cookie: bool | None = None,
    ) -> Result[OauthmodelTokenResponseV1]:
        """Grants an access token using a third-party platform token

        Grants an access token using a third-party platform token, such as Steam or Justice. Automatically creates an account if none exists for the given platform.
        All requests require an Authorization header with Basic access authentication
        constructed from the client ID and client secret. For publisher-game namespace schema : Specify only either platform_token or device_id. Request a device token grant with the `device_id` parameter against the game namespace. Request a third-party platform token grant with the `platform_token` parameter against the publisher namespace.
        ## 2FA remember device
        To remember device for 2FA, should provide cookie: device_token or header: Device-Token
        ## Supported platforms:
        - **steam**: The platform_token's value is the binary ticket returned by Steam.
        If this ticket was generated by Steam `GetAuthTicketForWebApi` with version >= 1.57, then platform token should use this style: `{identity}:{ticket}`, the `{identity}` was the parameter to call `GetAuthTicketForWebApi` when the ticket was created. Note: Do not contain `:` in this `{identity}`.
        - **steamopenid**: Steam's user authentication method using OpenID 2.0. The platform_token's value is URL generated by Steam on web authentication
        - **facebook**: The platform_token's value is the authorization code returned by Facebook OAuth
        - **google**: The platform_token's value is the authorization code or idToken returned by Google OAuth
        - **googleplaygames**: The platform_token's value is the authorization code or idToken returned by Google play games OAuth
        - **oculus**: The platform_token's value is a string composed of Oculus's user ID and the nonce separated by a colon (:).
        - **twitch**: The platform_token's value is the authorization code returned by Twitch OAuth.
        - **discord**: The platform_token's value is the authorization code returned by Discord OAuth
        - **android**: The device_id is the Android's device ID
        - **ios**: The device_id is the iOS's device ID.
        - **apple**: The platform_token's value is the authorization code or idToken returned by Apple OAuth.(We will use this code to generate APP token)
        - **device**: Every device that does'nt run Android and iOS is categorized as a device. The device_id is the device's ID.
        - **justice**: The platform_token's value is the designated user's access token.
        - **epicgames**: The platform_token's value is an access-token or authorization code obtained from Epicgames EOS Account Service.
        - **ps4**: The platform_token's value is the authorization code returned by Sony OAuth.
        - **ps5**: The platform_token's value is the authorization code returned by Sony OAuth.
        - **nintendo**: The platform_token's value is the id_token returned by Nintendo OAuth.
        - **awscognito**: The platform_token's value is the aws cognito access token or id token (JWT).
        - **live**: The platform_token's value is xbox XSTS token
        - **xblweb**: The platform_token's value is code returned by xbox after login
        - **netflix**: The platform_token's value is GAT (Gamer Access Token) returned by Netflix backend
        - **snapchat**: The platform_token's value is the authorization code returned by Snapchat OAuth.
        - **for specific generic oauth (OIDC)**: The platform_token's value should be the same type as created OIDC auth type whether it is auth code, idToken or bearerToken.

        ## Account Group
        Several platforms are grouped under account groups. The accounts on these platforms have the same platform user id.
        Login using one of these platform will returns the same IAM user.
        Following is the current registered account grouping:
        - Steam group(steamnetwork):
        - steam
        - steamopenid
        - PSN group(psn)
        - ps4web
        - ps4
        - ps5
        - XBOX group(xbox)
        - live
        - xblweb
        - Oculus group(oculusgroup)
        - oculus
        - oculusweb

        ## Access Token Content
        Following is the access token's content:
        - **namespace**. The namespace from which the service generated the token.
        - **display_name**. The display name of the sub. It is empty if the token is generated from the client credential
        - **roles**. The sub's roles. It is empty if the token is generated from the client credential
        - **namespace_roles**. The sub's roles scoped to namespace. Improvement from roles, which make the role scoped to specific namespace instead of global to publisher namespace
        - **permissions**. The sub or aud' permissions
        - **bans**. The sub's list of bans. It is used by the IAM client for validating the token.
        - **jflgs**. It stands for Justice Flags. It is a special flag used for storing additional status information regarding the sub. It is implemented as a bit mask. Following explains what each bit represents:
        - 1: Email Address Verified
        - 2: Phone Number Verified
        - 4: Anonymous
        - 8: Suspicious Login
        - **aud**. The aud is the client ID.
        - **iat**. The time the token issues at. It is in Epoch time format
        - **exp**. The time the token expires. It is in Epoch time format
        - **sub**. The UserID. The sub is omitted if the token is generated from client credential

        ## Bans
        The JWT contains user's active bans with its expiry date. List of ban types can be obtained from /bans.

        Args:
            platform_id: Third-party platform identifier
            additional_data: Metadata passed to the login success event.
            app_id: The application ID on the third-party platform that issued the ticket. Accepted only by platforms that authenticate their ticket against an application ID, which today means `steam` alone. Optional while the namespace is configured with a single App ID; mandatory once EnableMultipleAppIds is turned on for that platform's credential, where it must be one of the configured AppIds.
            client_id: Client ID, only accept UUID version 4 without hyphen
            code_verifier: RFC 7636 PKCE code verifier. Required when the platform authorization code was requested with a code_challenge, as the Discord Social SDK does by default on Android and Meta Quest. Must be 43 to 128 unreserved characters.
            create_headless: If directly create new account when not linked yet
            device_id: Device/hardware identifier
            mac_address: Mac address of device
            platform_token: Token from platform auth
            redirect_uri: The same redirect URI the client used when it requested the platform authorization code. Only read together with code_verifier, and required by platforms that verify the redirect URI at token exchange. Defaults to the redirect URI configured on the platform client when omitted.
            service_label: PSN service label used to verify the app ID on PS5 and PS4.
            skip_set_cookie: If need skip set cookie. Default is false
        """
        warnings.warn(
            "grant_by_platform_v3 is deprecated: use grant_by_platform() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/oauth/platforms/{platformId}/token"
            )
            .with_basic_auth()
            .with_path_param("platformId", platform_id)
        )
        form: dict[str, Any] = {}
        if additional_data is not None:
            form["additionalData"] = additional_data
        if app_id is not None:
            form["appId"] = app_id
        if client_id is not None:
            form["client_id"] = client_id
        if code_verifier is not None:
            form["code_verifier"] = code_verifier
        if create_headless is not None:
            form["createHeadless"] = create_headless
        if device_id is not None:
            form["device_id"] = device_id
        if mac_address is not None:
            form["macAddress"] = mac_address
        if platform_token is not None:
            form["platform_token"] = platform_token
        if redirect_uri is not None:
            form["redirect_uri"] = redirect_uri
        if service_label is not None:
            form["serviceLabel"] = service_label
        if skip_set_cookie is not None:
            form["skipSetCookie"] = skip_set_cookie
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenResponseV1.from_dict)

    async def list_revocations(self) -> Result[OauthapiRevocationList]:
        """Retrieves the token and user revocation list

        Returns a list of revoked users and revoked tokens, with revoked tokens in Bloom filter format.
        """
        builder = (
            self._sdk.raw()
            .get(self._sdk.config.base_url() + "/iam/v3/oauth/revocationlist")
            .with_basic_auth()
        )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthapiRevocationList.from_dict)

    async def revoke_token(
        self,
        *,
        token: str,
    ) -> Result[None]:
        """Revokes an access or refresh token

        Revokes a token, invalidating further use of the access or refresh token.

        Args:
            token: Access token / Refresh token
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/oauth/revoke")
            .with_basic_auth()
        )
        form: dict[str, Any] = {
            "token": token,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def login_simultaneous_v3(
        self,
        *,
        native_platform: str,
        native_platform_ticket: str,
        app_id: str | None = None,
        simultaneous_platform: str | None = None,
        simultaneous_ticket: str | None = None,
    ) -> Result[OauthmodelTokenResponse]:
        """Authenticates on two platforms simultaneously

        # ALPHA: Avoid using this operation for now. Contact AccelByte support for inquiries.

        Simultaneous login flow.

        The primary goals of this project are to entitle players to authenticate on a native PC platform(Steam/Epic) and the PlayStation platform,
        link their accounts, and provide support for platform sync with a valid third-party platform access token.

        ## Given a valid native ticket and empty simultaneous ticket, these cases fail
        - Native ticket's account is not linked AGS account yet
        - Native ticket's account is linked AGS account, but AGS account is not linked simultaneous platform yet
        - Native ticket's account is linked AGS account, AGS account is linked simultaneous platform but there is no available simultaneous token.(only if this platform is expected to store the platform token)

        ## Given a valid native ticket and empty simultaneous ticket, this case succeeds
        - Native ticket's account already linked AGS account, this AGS account already linked simultaneous platform. There is valid simultaneous token.(this is required only when this simultaneous is expected to cache platform token)

        ## Given a valid native ticket token and valid simultaneous ticket, these cases fail
        #### Native ticket's account is already linked with AGS account
        - Native linked AGS account is linked this simultaneous platform but is different with simultaneous ticket's account
        - Native linked AGS account is not linked with simultaneous but has a linking history with simultaneous platform and it is different with simultaneous ticket's account
        #### Native ticket's account is not linked with AGS account and Simultaneous ticket's account is already linked wth AGS account
        - Simultaneous linked AGS account is linked this native platform but is different with native ticket's account
        - Simultaneous linked AGS account is not linked with native but has a linking history with native platform and it is different with native ticket's account

        ## Given a valid native ticket and valid simultaneous ticket, these cases succeed
        - Native ticket's account & Simultaneous ticket's account are both not linked to AGS account yet
        - Native ticket's account & Simultaneous ticket's account are already linked to same AGS account

        Args:
            app_id: The application ID on the third-party platform that issued the ticket. Accepted only by platforms that authenticate their ticket against an application ID, which today means `steam` alone. Optional while the namespace is configured with a single App ID; mandatory once EnableMultipleAppIds is turned on for that platform's credential, where it must be one of the configured AppIds.
            simultaneous_platform: Platform to authenticate on simultaneously (e.g., psn).
            simultaneous_ticket: Simultaneous ticket, can be authCode,authTicket,authToken
            native_platform: Native PC platform ID (e.g., steam, epicgames).
            native_platform_ticket: Authentication ticket from the native platform.
        """
        warnings.warn(
            "login_simultaneous_v3 is deprecated: use login_simultaneous() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/oauth/simultaneousLogin")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "nativePlatform": native_platform,
            "nativePlatformTicket": native_platform_ticket,
        }
        if app_id is not None:
            form["appId"] = app_id
        if simultaneous_platform is not None:
            form["simultaneousPlatform"] = simultaneous_platform
        if simultaneous_ticket is not None:
            form["simultaneousTicket"] = simultaneous_ticket
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenResponse.from_dict)

    async def grant_token_v3(
        self,
        *,
        grant_type: str,
        additional_data: str | None = None,
        client_id: str | None = None,
        client_secret: str | None = None,
        code: str | None = None,
        code_verifier: str | None = None,
        extend_namespace: str | None = None,
        extend_exp: bool | None = None,
        password: str | None = None,
        redirect_uri: str | None = None,
        refresh_token: str | None = None,
        scope: str | None = None,
        username: str | None = None,
    ) -> Result[OauthmodelTokenWithDeviceCookieResponse]:
        """Generates an OAuth2 access token

        Generates access tokens using one of these OAuth 2.0 grant types:
        1. Grant Type == `authorization_code`:
        It generates the user token by given the authorization
        code generated by the `/iam/v3/authenticate` operation. It should also pass
        in the `redirect_uri`, which should be the same as generating the
        authorization code request.
        2. Grant Type == `password`:
        The grant type to use for authenticating a user, whether it's by email / username and password combination
        or through platform.
        3. Grant Type == `refresh_token`:
        Used to get a new access token for a valid refresh token.
        4. Grant Type == `client_credentials`:
        It generates a token by checking the client credentials provided through Authorization header.
        5. Grant Type == `urn:ietf:params:oauth:grant-type:extend_client_credentials`:
        It generates a token by checking the client credentials provided through Authorization header.
        It only allows publisher/studio namespace client.
        In generated token:
        1. There wil be no roles, namespace_roles & permission.
        2. The scope defaults to 'extend'.
        3. There will have a new field 'extend_namespace', the value comes from the `extendNamespace` field in the request.

        ## Access Token Content
        Following is the access token's content:
        - **namespace**. It is the namespace the token was generated from.
        - **display_name**. The display name of the sub. It is empty if the token is generated from the client credential
        - **roles**. The sub's roles. It is empty if the token is generated from the client credential
        - **namespace_roles**. The sub's roles scoped to namespace. Improvement from roles, which make the role scoped to specific namespace instead of global to publisher namespace
        - **permissions**. The sub or aud' permissions
        - **bans**. The sub's list of bans. It is used by the IAM client for validating the token.
        - **jflgs**. It stands for Justice Flags. It is a special flag used for storing additional status information regarding the sub. It is implemented as a bit mask. Following explains what each bit represents:
        - 1: Email Address Verified
        - 2: Phone Number Verified
        - 4: Anonymous
        - 8: Suspicious Login
        - **aud**. The aud is the targeted resource server.
        - **iat**. The time the token issues at. It is in Epoch time format
        - **exp**. The time the token expires. It is in Epoch time format
        - **client_id**. The UserID. The sub is omitted if the token is generated from client credential
        - **scope**. The scope of the access request, expressed as a list of space-delimited, case-sensitive strings

        ## Bans
        The JWT contains user's active bans with its expiry date. List of ban types can be obtained from /bans.
        ## Device Cookie Validation
        _**For grant type 'password' only**_
        Device Cookie is used to protect the user account from brute force login attack, more detail from OWASP.
        The operation reads the device cookie from the **Auth-Trust-Id** header. If not found, a new cookie is generated and returned as **auth_trust_id** in the response on successful login.
        ## Track Login History
        The operation tracks login history to detect suspicious login activity. Provide **Device-Id** (alphanumeric) in the request header; if absent, it defaults to 'unknown'.
        Align with General Data Protection Regulation in Europe, user login history will be kept within 28 days by default'
        ## 2FA remember device
        To remember device for 2FA, should provide cookie: device_token or header: Device-Token
        ## Response note
        If it is a user token request and user hasn't accepted required legal policy, the field `is_comply` will be false in response and responsed token will have no permission.

        Args:
            additional_data: Metadata passed to the login success event.
            client_id: Client Id (used with grant type 'authorization_code')
            client_secret: Confidential Client Secret (used with grant type 'authorization_code' when using confidential client with client_secret_post authentication method, i.e. not using HTTP Basic authentication)
            code: The authorization code received from the authorization server (used with grant type 'authorization_code')
            code_verifier: Code verifier received from the authorization server
            extend_namespace: Extend namespace, Used on grant type 'urn:ietf:params:oauth:grant-type:extend_client_credentials'.
            extend_exp: Whether to extend the refresh token lifetime. Only available for grant type 'password'.
            password: Password (used with grant type 'password')
            redirect_uri: Redirect URI (used with grant type 'authorization_code')
            refresh_token: Refresh Token (used with grant type 'refresh_token'). This field is optional if the request header provides the 'refresh_token' cookie
            scope: Access token scopes to request. Separate values with whitespace. Used with grant types `password` and `client_credentials`.
            username: User Name (used with grant type 'password')
            grant_type: OAuth 2.0 grant type. Supported values: authorization_code, password, refresh_token, client_credentials.
        """
        warnings.warn(
            "grant_token_v3 is deprecated: use grant_token() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/oauth/token")
            .with_basic_auth()
        )
        form: dict[str, Any] = {
            "grant_type": grant_type,
        }
        if additional_data is not None:
            form["additionalData"] = additional_data
        if client_id is not None:
            form["client_id"] = client_id
        if client_secret is not None:
            form["client_secret"] = client_secret
        if code is not None:
            form["code"] = code
        if code_verifier is not None:
            form["code_verifier"] = code_verifier
        if extend_namespace is not None:
            form["extendNamespace"] = extend_namespace
        if extend_exp is not None:
            form["extend_exp"] = extend_exp
        if password is not None:
            form["password"] = password
        if redirect_uri is not None:
            form["redirect_uri"] = redirect_uri
        if refresh_token is not None:
            form["refresh_token"] = refresh_token
        if scope is not None:
            form["scope"] = scope
        if username is not None:
            form["username"] = username
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenWithDeviceCookieResponse.from_dict)

    async def verify_token(
        self,
        *,
        token: str,
    ) -> Result[OauthmodelTokenResponse]:
        """Verifies an OAuth2 token

        Verifies a token and returns its claims if valid.

        Args:
            token: Access or refresh token to verify.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/oauth/verify")
            .with_basic_auth()
        )
        form: dict[str, Any] = {
            "token": token,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenResponse.from_dict)

    async def authenticate_platform(
        self,
        *,
        platform_id: str,
        state: str,
        code: str | None = None,
        error: str | None = None,
        openid_assoc_handle: str | None = None,
        openid_claimed_id: str | None = None,
        openid_identity: str | None = None,
        openid_mode: str | None = None,
        openid_ns: str | None = None,
        openid_op_endpoint: str | None = None,
        openid_response_nonce: str | None = None,
        openid_return_to: str | None = None,
        openid_sig: str | None = None,
        openid_signed: str | None = None,
    ) -> Result[None]:
        """Authenticates a user via a third-party platform

        Authenticates a user via a third-party platform. Deactivated or login-banned users cannot log in.
        If already linked with justice account or match SSO condition, will redirect to client's redirect URL with code. then invoke '/iam/v3/oauth/token' with grant_type=authorization_code
        If already not linked with justice account and not match SSO condition, will redirect to client's account linking page
        ## Supported platforms:
        - **steamopenid**Steam login page redirects to this operation after login success
        as defined in the openID request parameter `openid.return_to` when request login to steam
        https://openid.net/specs/openid-authentication-2_0.html#anchor27
        - **ps4web**PS4 login page redirects to this operation after login success
        as defined in the authorization request parameter `redirect_uri`
        https://ps4.siedev.net/resources/documents/WebAPI/1/Auth_WebAPI-Reference/0002.html#0GetAccessTokenUsingAuthorizationCode
        - **xblweb**XBL login page redirects to this operation after login success
        as defined in the authorization request parameter `redirect_uri`
        - **epicgames**Epicgames login page redirects to this operation after login success
        or an error occurred. If error, it redirects to the login page.
        - **twitch**Twitch login page redirects to this operation after login success
        as defined in the authorization request parameter `redirect_uri`
        - **facebook**Facebook login page redirects to this operation after login success
        as defined in the authorization request parameter `redirect_uri`
        - **google**Google login page redirects to this operation after login success
        as defined in the authorization request parameter `redirect_uri`
        - **snapchat**Snapchat login page redirects to this operation after login success
        as defined in the authorization request parameter `redirect_uri`
        - **discord**Discord login page redirects to this operation after login success
        as defined in the authorization request parameter `redirect_uri`

        Args:
            platform_id: Third-party platform identifier
            code: The authorization code from 3rd party OAuth server
            error: The error message from 3rd party OAuth server
            openid_assoc_handle: [steamopenid] Steam OpenID response parameters https://openid.net/specs/openid-authentication-2_0.html#positive_assertions
            openid_claimed_id: [steamopenid] Steam OpenID response parameters https://openid.net/specs/openid-authentication-2_0.html#positive_assertions
            openid_identity: [steamopenid] Steam OpenID response parameters https://openid.net/specs/openid-authentication-2_0.html#positive_assertions
            openid_mode: [steamopenid] Steam OpenID response parameters https://openid.net/specs/openid-authentication-2_0.html#positive_assertions
            openid_ns: [steamopenid] Steam OpenID response parameters https://openid.net/specs/openid-authentication-2_0.html#positive_assertions
            openid_op_endpoint: [steamopenid] Steam OpenID response parameters https://openid.net/specs/openid-authentication-2_0.html#positive_assertions
            openid_response_nonce: [steamopenid] Steam OpenID response parameters https://openid.net/specs/openid-authentication-2_0.html#positive_assertions
            openid_return_to: [steamopenid] Steam OpenID response parameters https://openid.net/specs/openid-authentication-2_0.html#positive_assertions
            openid_sig: [steamopenid] Steam OpenID response parameters https://openid.net/specs/openid-authentication-2_0.html#positive_assertions
            openid_signed: [steamopenid] Steam OpenID response parameters https://openid.net/specs/openid-authentication-2_0.html#positive_assertions
            state: State value containing the authorization request ID, used to match this callback to the original authorization request.
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/platforms/{platformId}/authenticate"
            )
            .with_bearer_token()
            .with_path_param("platformId", platform_id)
        )
        if code is not None:
            builder = builder.with_query_param("code", code)
        if error is not None:
            builder = builder.with_query_param("error", error)
        if openid_assoc_handle is not None:
            builder = builder.with_query_param(
                "openid.assoc_handle", openid_assoc_handle
            )
        if openid_claimed_id is not None:
            builder = builder.with_query_param("openid.claimed_id", openid_claimed_id)
        if openid_identity is not None:
            builder = builder.with_query_param("openid.identity", openid_identity)
        if openid_mode is not None:
            builder = builder.with_query_param("openid.mode", openid_mode)
        if openid_ns is not None:
            builder = builder.with_query_param("openid.ns", openid_ns)
        if openid_op_endpoint is not None:
            builder = builder.with_query_param("openid.op_endpoint", openid_op_endpoint)
        if openid_response_nonce is not None:
            builder = builder.with_query_param(
                "openid.response_nonce", openid_response_nonce
            )
        if openid_return_to is not None:
            builder = builder.with_query_param("openid.return_to", openid_return_to)
        if openid_sig is not None:
            builder = builder.with_query_param("openid.sig", openid_sig)
        if openid_signed is not None:
            builder = builder.with_query_param("openid.signed", openid_signed)
        builder = builder.with_query_param("state", state)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def verify_platform_token(
        self,
        *,
        platform_id: str,
        platform_token: str,
        app_id: str | None = None,
    ) -> Result[OauthmodelPlatformTokenRefreshResponse]:
        """Verifies a third-party platform token

        Verifies the third-party platform token. For some platforms, also refreshes the token stored in IAM. Does not generate any event or AccelByte access/refresh token.
        Game clients can use this to refresh a third-party token when a platform token not found error occurs (for example, a 404 from IAP/DLC).

        ## Platforms will refresh stored token:
        - **twitch**: The `platform_token`'s value is the authorization code returned by Twitch OAuth.
        - **epicgames**: The `platform_token`'s value is an access-token or authorization code obtained from Epicgames EOS Account Service.
        - **ps4**: The `platform_token`'s value is the authorization code returned by Sony OAuth.
        - **ps5**: The `platform_token`'s value is the authorization code returned by Sony OAuth.
        - **amazon**: The `platform_token`'s value is authorization code.
        - **awscognito**: The `platform_token`'s value is the aws cognito access token or id token (JWT).
        - **live**: The `platform_token`'s value is xbox XSTS token
        - **snapchat**: The `platform_token`'s value is the authorization code returned by Snapchat OAuth.
        - **for specific generic oauth (OIDC)**: The `platform_token`'s value should be the same type as created OIDC auth type whether auth code, idToken, or bearerToken.

        Args:
            platform_id: Third-party platform identifier
            app_id: The application ID on the third-party platform that issued the ticket. Accepted only by platforms that authenticate their ticket against an application ID, which today means `steam` alone. Optional while the namespace is configured with a single App ID; mandatory once EnableMultipleAppIds is turned on for that platform's credential, where it must be one of the configured AppIds.
            platform_token: The token obtained from the third-party platform. Accepted format varies by platform; see the operation description for details.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/platforms/{platformId}/token/verify"
            )
            .with_bearer_token()
            .with_path_param("platformId", platform_id)
        )
        form: dict[str, Any] = {
            "platform_token": platform_token,
        }
        if app_id is not None:
            form["appId"] = app_id
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelPlatformTokenRefreshResponse.from_dict)

    async def exchange_token_v3(
        self,
        *,
        code: str,
        additional_data: str | None = None,
    ) -> Result[OauthmodelTokenResponse]:
        """Generates a target token by exchanging a code

        Generates a target token by exchanging a code from a previous token request. Requires a basic header with ClientID and Secret matching the ClientID used in `/iam/v3/namespace/{namespace}/token/request`. Generate the code using `/iam/v3/namespace/{namespace}/token/request`.

        Args:
            additional_data: Info passed to the login success event.
            code: Code from request target token response
        """
        warnings.warn(
            "exchange_token_v3 is deprecated: use exchange_token() instead. This is API v3, an older version kept for compatibility.",
            DeprecationWarning,
            stacklevel=2,
        )
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/token/exchange")
            .with_basic_auth()
        )
        form: dict[str, Any] = {
            "code": code,
        }
        if additional_data is not None:
            form["additionalData"] = additional_data
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenResponse.from_dict)

    async def handle_web_upgrade_forward(
        self,
        *,
        upgrade_success_token: str,
        client_id: str | None = None,
    ) -> Result[None]:
        """Handles the forward redirect for account upgrade

        In login website based flow, after account upgraded, we need this API to handle the forward

        Args:
            client_id: OAuth client ID for the upgrade flow.
            upgrade_success_token: Token returned on successful account upgrade.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v3/upgrade/forward")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "upgrade_success_token": upgrade_success_token,
        }
        if client_id is not None:
            form["client_id"] = client_id
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)

    async def authenticate_with_link(
        self,
        *,
        client_id: str,
        linking_token: str,
        password: str,
        username: str,
        extend_exp: bool | None = None,
    ) -> Result[AuthenticateWithLinkResult]:
        """Authenticates a user and links a platform account

        Authenticates a user account and links a platform account. Validates the user's email or username and password.

        If the user has 2FA enabled, verify the returned `mfa_token` using the MFA verify operation.

        ## Device Cookie Validation

        Device Cookie protects the user account from brute force login attacks, [more detail from OWASP](https://owasp.org/www-community/Slow_Down_Online_Guessing_Attacks_with_Device_Cookies).
        Reads the device cookie from cookie **auth-trust-id**. If no device cookie exists, generates a new one and sets it into the cookie on successful authentication.

        Args:
            extend_exp: Whether to extend the refresh token's lifetime.
            client_id: OAuth client ID.
            linking_token: Platform linking Token
            password: Account password
            username: Account username
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/oauth/authenticateWithLink")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "client_id": client_id,
            "linkingToken": linking_token,
            "password": password,
            "username": username,
        }
        if extend_exp is not None:
            form["extend_exp"] = extend_exp
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        http = response.ok
        if http.status_code == 202:
            return parse(
                http,
                lambda d: AuthenticateWithLinkResult(
                    accepted=OauthmodelLoginQueueTicketResponse.from_dict(d)
                ),
            )
        return parse(
            http,
            lambda d: AuthenticateWithLinkResult(
                ok=OauthmodelTokenResponse.from_dict(d)
            ),
        )

    async def generate_token_for_headless_account(
        self,
        *,
        linking_token: str,
        additional_data: str | None = None,
        extend_exp: bool | None = None,
    ) -> Result[GenerateTokenForHeadlessAccountResult]:
        """Creates a headless account after platform authentication and returns a token

        Creates a headless account after authenticating with a third-party platform, and returns an access token. The `linkingToken` comes from the platform token operation when the platform account has no linked AccelByte account.

        Args:
            additional_data: Supplemental information passed to the login success event.
            extend_exp: Whether to extend the refresh token's lifetime.
            linking_token: Platform linking Token
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/oauth/headless/token")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "linkingToken": linking_token,
        }
        if additional_data is not None:
            form["additionalData"] = additional_data
        if extend_exp is not None:
            form["extend_exp"] = extend_exp
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        http = response.ok
        if http.status_code == 202:
            return parse(
                http,
                lambda d: GenerateTokenForHeadlessAccountResult(
                    accepted=OauthmodelLoginQueueTicketResponse.from_dict(d)
                ),
            )
        return parse(
            http,
            lambda d: GenerateTokenForHeadlessAccountResult(
                ok=OauthmodelTokenResponse.from_dict(d)
            ),
        )

    async def verify_mfa_code(
        self,
        *,
        code: str,
        factor: str,
        mfa_token: str,
        remember_device: bool,
    ) -> Result[VerifyMfaCodeResult]:
        """Verifies a 2FA code during login

        Verifies the 2FA code during the login flow.

        ## 2FA remember device
        To persist device trust for 2FA, provide cookie: device_token or header: Device-Token.

        Args:
            code: The 2FA verification code.
            factor: The 2FA method used.
            mfa_token: The MFA token received from the login operation.
            remember_device: Whether to remember this device and skip 2FA on future logins.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/oauth/mfa/verify")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "code": code,
            "factor": factor,
            "mfaToken": mfa_token,
            "rememberDevice": remember_device,
        }
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        http = response.ok
        if http.status_code == 202:
            return parse(
                http,
                lambda d: VerifyMfaCodeResult(
                    accepted=OauthmodelLoginQueueTicketResponse.from_dict(d)
                ),
            )
        return parse(
            http, lambda d: VerifyMfaCodeResult(ok=OauthmodelTokenResponse.from_dict(d))
        )

    async def grant_by_platform(
        self,
        *,
        platform_id: str,
        code_challenge: str | None = None,
        code_challenge_method: str | None = None,
        additional_data: str | None = None,
        app_id: str | None = None,
        client_id: str | None = None,
        code_verifier: str | None = None,
        create_headless: bool | None = None,
        device_id: str | None = None,
        mac_address: str | None = None,
        platform_token: str | None = None,
        redirect_uri: str | None = None,
        service_label: float | None = None,
        skip_set_cookie: bool | None = None,
    ) -> Result[GrantByPlatformResult]:
        """Generates an OAuth2 access token using a third-party platform credential

        Performs a token grant using a third-party platform credential, e.g. Steam, Justice. Automatically creates an account if the platform has no existing account.

        Requires Basic access authentication using client ID and client secret in the Authorization header. For publisher-game namespace schema: specify either platform_token or device_id. Device token grants use the device_id parameter against the game namespace. Other third-party platform token grants use platform_token against the publisher namespace.

        ## 2FA remember device
        To remember device for 2FA, provide cookie: device_token or header: Device-Token
        ## Supported platforms:
        - **steam**: The platform_token's value is the binary ticket returned by Steam.
        If this ticket was generated by Steam GetAuthTicketForWebApi with version >= 1.57, then platform token should use this style: `{identity}:{ticket}`, the `{identity}` was the parameter to call GetAuthTicketForWebApi when the ticket was created. Note: Do not contain `:` in this `{identity}`.
        - **steamopenid**: Steam's user authentication method using OpenID 2.0. The platform_token's value is URL generated by Steam on web authentication
        - **facebook**: The platform_token's value is the authorization code returned by Facebook OAuth
        - **google**: The platform_token's value is the authorization code or `idToken` returned by Google OAuth
        - **googleplaygames**: The platform_token's value is the authorization code or `idToken` returned by Google play games OAuth
        - **oculus**: The platform_token's value is a string composed of Oculus's user ID and the nonce separated by a colon (:).
        - **twitch**: The platform_token's value is the authorization code returned by Twitch OAuth.
        - **discord**: The platform_token's value is the authorization code returned by Discord OAuth
        - **android**: The device_id is the Android's device ID
        - **ios**: The device_id is the iOS's device ID.
        - **apple**: The platform_token's value is the authorization code or `idToken` returned by Apple OAuth.(We will use this code to generate APP token)
        - **device**: Every device that does'nt run Android and iOS is categorized as a device. The device_id is the device's ID.
        - **justice**: The platform_token's value is the designated user's access token.
        - **epicgames**: The platform_token's value is an access-token or authorization code obtained from Epicgames EOS Account Service.
        - **ps4**: The platform_token's value is the authorization code returned by Sony OAuth.
        - **ps5**: The platform_token's value is the authorization code returned by Sony OAuth.
        - **nintendo**: The platform_token's value is the id_token returned by Nintendo OAuth.
        - **awscognito**: The platform_token's value is the aws cognito access token or id token (JWT).
        - **live**: The platform_token's value is xbox XSTS token
        - **xblweb**: The platform_token's value is code returned by xbox after login
        - **netflix**: The platform_token's value is GAT (Gamer Access Token) returned by Netflix backend
        - **snapchat**: The platform_token's value is the authorization code returned by Snapchat OAuth.
        - **for specific generic oauth (OIDC)**: The platform_token's value should be the same type as created OIDC auth type whether it is auth code, `idToken`, or `bearerToken`.

        ## Account Group
        Platforms are grouped into account groups. The accounts on these platforms have the same platform user id.
        Login using one of these platform will returns the same IAM user.
        Following is the current registered account grouping:
        - Steam group(steamnetwork):
        - steam
        - steamopenid
        - PSN group(psn)
        - ps4web
        - ps4
        - ps5
        - XBOX group(xbox)
        - live
        - xblweb
        - Oculus group(oculusgroup)
        - oculus
        - oculusweb

        ## Access Token Content
        Following is the access token's content:
        - **namespace**. It is the namespace the token was generated from.
        - **display_name**. The display name of the sub. It is empty if the token is generated from the client credential
        - **roles**. The sub's roles. It is empty if the token is generated from the client credential
        - **namespace_roles**. The sub's roles scoped to namespace. Improvement from roles, which make the role scoped to specific namespace instead of global to publisher namespace
        - **permissions**. The sub or aud' permissions
        - **bans**. The sub's list of bans. The IAM client uses it to validate the token.
        - **jflgs**. It stands for Justice Flags. It is a special flag used for storing additional status information regarding the sub. It is implemented as a bit mask. Following explains what each bit represents:
        - 1: Email Address Verified
        - 2: Phone Number Verified
        - 4: Anonymous
        - 8: Suspicious Login
        - **aud**. The aud is the client ID.
        - **iat**. The time the token issues at. It is in Epoch time format
        - **exp**. The time the token expires. It is in Epoch time format
        - **sub**. The UserID. The sub is omitted if the token is generated from client credential

        ## Bans
        The JWT contains user's active bans with its expiry date. List of ban types can be obtained from /bans.

        Args:
            platform_id: Third-party platform identifier
            code_challenge: Value generated by transforming code verifier using code challenge method.
            code_challenge_method: The method used to transform the code verifier into a code challenge.
            additional_data: Supplemental information passed to the login success event.
            app_id: The application ID on the third-party platform that issued the ticket. Accepted only by platforms that authenticate their ticket against an application ID, which today means `steam` alone. Optional while the namespace is configured with a single App ID; mandatory once EnableMultipleAppIds is turned on for that platform's credential, where it must be one of the configured AppIds.
            client_id: Client ID, only accept UUID version 4 without hyphen
            code_verifier: RFC 7636 PKCE code verifier. Required when the platform authorization code was requested with a code_challenge, as the Discord Social SDK does by default on Android and Meta Quest. Must be 43 to 128 unreserved characters.
            create_headless: If directly create new account when not linked yet
            device_id: Device/hardware identifier
            mac_address: Mac address of device
            platform_token: Token from platform auth
            redirect_uri: The same redirect URI the client used when it requested the platform authorization code. Only read together with code_verifier, and required by platforms that verify the redirect URI at token exchange. Defaults to the redirect URI configured on the platform client when omitted.
            service_label: Service label used to verify the PSN app when AppId applies to ps5 or ps4.
            skip_set_cookie: If need skip set cookie. Default is false
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v4/oauth/platforms/{platformId}/token"
            )
            .with_basic_auth()
            .with_path_param("platformId", platform_id)
        )
        if code_challenge is not None:
            builder = builder.with_query_param("code_challenge", code_challenge)
        if code_challenge_method is not None:
            builder = builder.with_query_param(
                "code_challenge_method", code_challenge_method
            )
        form: dict[str, Any] = {}
        if additional_data is not None:
            form["additionalData"] = additional_data
        if app_id is not None:
            form["appId"] = app_id
        if client_id is not None:
            form["client_id"] = client_id
        if code_verifier is not None:
            form["code_verifier"] = code_verifier
        if create_headless is not None:
            form["createHeadless"] = create_headless
        if device_id is not None:
            form["device_id"] = device_id
        if mac_address is not None:
            form["macAddress"] = mac_address
        if platform_token is not None:
            form["platform_token"] = platform_token
        if redirect_uri is not None:
            form["redirect_uri"] = redirect_uri
        if service_label is not None:
            form["serviceLabel"] = service_label
        if skip_set_cookie is not None:
            form["skipSetCookie"] = skip_set_cookie
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        http = response.ok
        if http.status_code == 202:
            return parse(
                http,
                lambda d: GrantByPlatformResult(
                    accepted=OauthmodelLoginQueueTicketResponse.from_dict(d)
                ),
            )
        return parse(
            http,
            lambda d: GrantByPlatformResult(ok=OauthmodelTokenResponse.from_dict(d)),
        )

    async def login_simultaneous(
        self,
        *,
        native_platform: str,
        native_platform_ticket: str,
        code_challenge: str | None = None,
        code_challenge_method: str | None = None,
        app_id: str | None = None,
        simultaneous_platform: str | None = None,
        simultaneous_ticket: str | None = None,
    ) -> Result[LoginSimultaneousResult]:
        """Authenticates using simultaneous platform credentials

        **This operation is in ALPHA. Do not use it in production; contact AccelByte support for inquiries.**

        Simultaneous login flow.

        The primary goals of this project are to entitle players to authenticate on a native PC platform (Steam/Epic) and the PlayStation platform,
        link their accounts, and provide support for platform sync with a valid 3rd platform access token.

        ## Given a valid native ticket and empty simultaneous ticket, these cases will fail
        - Native ticket's account is not linked to an AGS account yet
        - Native ticket's account is linked to an AGS account, but the AGS account is not linked to the simultaneous platform yet
        - Native ticket's account is linked to an AGS account, the AGS account is linked to the simultaneous platform, but there is no available simultaneous token (only when this platform is configured to store the platform token)

        ## Given a valid native ticket and empty simultaneous ticket, this case will succeed
        - Native ticket's account is already linked to an AGS account, this AGS account is already linked to the simultaneous platform, and there is a valid simultaneous token (required only when this platform is configured to cache the platform token)

        ## Given a valid native ticket token and valid simultaneous ticket, these cases will fail
        #### Native ticket's account is already linked with AGS account
        - Native linked AGS account is linked to this simultaneous platform but is different from the simultaneous ticket's account
        - Native linked AGS account is not linked with simultaneous but has a linking history with the simultaneous platform and it is different from the simultaneous ticket's account
        #### Native ticket's account is not linked with AGS account and Simultaneous ticket's account is already linked with AGS account
        - Simultaneous linked AGS account is linked to this native platform but is different from the native ticket's account
        - Simultaneous linked AGS account is not linked with native but has a linking history with the native platform and it is different from the native ticket's account

        ## Given a valid native ticket and valid simultaneous ticket, these cases will succeed
        - Native ticket's account & Simultaneous ticket's account are both not linked to an AGS account yet
        - Native ticket's account & Simultaneous ticket's account are already linked to the same AGS account

        Args:
            code_challenge: Value generated by transforming code verifier using code challenge method.
            code_challenge_method: The method used to transform the code verifier into a code challenge.
            app_id: The application ID on the third-party platform that issued the ticket. Accepted only by platforms that authenticate their ticket against an application ID, which today means `steam` alone. Optional while the namespace is configured with a single App ID; mandatory once EnableMultipleAppIds is turned on for that platform's credential, where it must be one of the configured AppIds.
            simultaneous_platform: Identifier of the simultaneous platform.
            simultaneous_ticket: Simultaneous ticket, can be authCode,authTicket,authToken
            native_platform: Identifier of the native PC platform.
            native_platform_ticket: Authentication ticket from the native PC platform.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/oauth/simultaneousLogin")
            .with_bearer_token()
        )
        if code_challenge is not None:
            builder = builder.with_query_param("code_challenge", code_challenge)
        if code_challenge_method is not None:
            builder = builder.with_query_param(
                "code_challenge_method", code_challenge_method
            )
        form: dict[str, Any] = {
            "nativePlatform": native_platform,
            "nativePlatformTicket": native_platform_ticket,
        }
        if app_id is not None:
            form["appId"] = app_id
        if simultaneous_platform is not None:
            form["simultaneousPlatform"] = simultaneous_platform
        if simultaneous_ticket is not None:
            form["simultaneousTicket"] = simultaneous_ticket
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        http = response.ok
        if http.status_code == 202:
            return parse(
                http,
                lambda d: LoginSimultaneousResult(
                    accepted=OauthmodelLoginQueueTicketResponse.from_dict(d)
                ),
            )
        return parse(
            http,
            lambda d: LoginSimultaneousResult(ok=OauthmodelTokenResponse.from_dict(d)),
        )

    async def grant_token(
        self,
        *,
        grant_type: str,
        code_challenge: str | None = None,
        code_challenge_method: str | None = None,
        additional_data: str | None = None,
        client_id: str | None = None,
        client_secret: str | None = None,
        code: str | None = None,
        code_verifier: str | None = None,
        extend_namespace: str | None = None,
        extend_exp: bool | None = None,
        login_queue_ticket: str | None = None,
        password: str | None = None,
        redirect_uri: str | None = None,
        refresh_token: str | None = None,
        scope: str | None = None,
        username: str | None = None,
    ) -> Result[GrantTokenResult]:
        """Generates an OAuth2 access token

        Supports grant type:
        1. Grant Type == `authorization_code`:
        It generates the user token by given the authorization
        code generated by the authentication flow. It should also pass
        in the redirect_uri, which should be the same as generating the
        authorization code request.
        2. Grant Type == `password`:
        The grant type to use for authenticating a user, whether it's by email / username and password combination
        or through platform.
        3. Grant Type == `refresh_token`:
        Used to get a new access token for a valid refresh token.
        4. Grant Type == `client_credentials`:
        It generates a token by checking the client credentials provided through Authorization header.
        5. Grant Type == `urn:ietf:params:oauth:grant-type:extend_client_credentials`:
        It generates a token by checking the client credentials provided through Authorization header.
        It only allows publisher/studio namespace client.
        In generated token:
        1. There will be no roles, namespace_roles & permission.
        2. The scope defaults to 'extend'.
        3. There will have a new field 'extend_namespace', the value is from the token request.
        6. Grant Type == `urn:ietf:params:oauth:grant-type:login_queue_ticket`:
        It generates a token by validating the login queue ticket against login queue service.

        ## Access Token Content
        Following is the access token's content:
        - **namespace**. It is the namespace the token was generated from.
        - **display_name**. The display name of the sub. It is empty if the token is generated from the client credential
        - **roles**. The sub's roles. It is empty if the token is generated from the client credential
        - **namespace_roles**. The sub's roles scoped to namespace. Improvement from roles, which make the role scoped to specific namespace instead of global to publisher namespace
        - **permissions**. The sub or aud' permissions
        - **bans**. The sub's list of bans. It is used by the IAM client for validating the token.
        - **jflgs**. It stands for Justice Flags. It is a special flag used for storing additional status information regarding the sub. It is implemented as a bit mask. Following explains what each bit represents:
        - 1: Email Address Verified
        - 2: Phone Number Verified
        - 4: Anonymous
        - 8: Suspicious Login
        - **aud**. The aud is the targeted resource server.
        - **iat**. The time the token issues at. It is in Epoch time format
        - **exp**. The time the token expires. It is in Epoch time format
        - **client_id**. The UserID. The sub is omitted if the token is generated from client credential
        - **scope**. The scope of the access request, expressed as a list of space-delimited, case-sensitive strings

        ## Bans
        The JWT contains user's active bans with its expiry date. List of ban types can be obtained from /bans.
        ## Device Cookie Validation
        _**For grant type 'password' only**_
        Device Cookie protects the user account from brute force login attacks, more detail from OWASP.
        Reads the device cookie from request header **Auth-Trust-Id**. If no device cookie exists, it generates a new one and sets it into response body **auth_trust_id** when login succeeds.
        ## Track Login History
        Tracks login history to detect suspicious login activity, please provide **Device-Id** (alphanumeric) in request header parameter otherwise it will set to 'unknown'.
        Align with General Data Protection Regulation in Europe, user login history is retained for up to 28 days by default'
        ## 2FA remember device
        To remember device for 2FA, should provide cookie: device_token or header: Device-Token
        ## Response note
        If it is a user token request and user hasn't accepted required legal policy, the field `is_comply` will be false in response and returned token will have no permission.

        Args:
            code_challenge: Value generated by transforming code verifier using code challenge method.
            code_challenge_method: The method used to transform the code verifier into a code challenge.
            additional_data: Supplemental information passed to the login success event.
            client_id: Client Id (used with grant type 'authorization_code')
            client_secret: Confidential Client Secret (used with grant type 'authorization_code' when using confidential client with client_secret_post authentication method, i.e. not using HTTP Basic authentication)
            code: The authorization code received from the authorization server (used with grant type 'authorization_code')
            code_verifier: Code verifier received from the authorization server
            extend_namespace: Extend namespace, Used on grant type 'urn:ietf:params:oauth:grant-type:extend_client_credentials'.
            extend_exp: Whether to extend the refresh token's lifetime. Only applies to the password grant type.
            login_queue_ticket: Login queue ticket(used with grant type `urn:ietf:params:oauth:grant-type:login_queue_ticket`)
            password: Password (used with grant type 'password')
            redirect_uri: Redirect URI (used with grant type 'authorization_code')
            refresh_token: Refresh Token (used with grant type 'refresh_token'). This field is optional if the request header provides the 'refresh_token' cookie
            scope: Scope of the access token when using the `password` or `client_credentials` grant type. Values are space-delimited.
            username: User Name (used with grant type 'password')
            grant_type: The OAuth2 grant type.
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/oauth/token")
            .with_basic_auth()
        )
        if code_challenge is not None:
            builder = builder.with_query_param("code_challenge", code_challenge)
        if code_challenge_method is not None:
            builder = builder.with_query_param(
                "code_challenge_method", code_challenge_method
            )
        form: dict[str, Any] = {
            "grant_type": grant_type,
        }
        if additional_data is not None:
            form["additionalData"] = additional_data
        if client_id is not None:
            form["client_id"] = client_id
        if client_secret is not None:
            form["client_secret"] = client_secret
        if code is not None:
            form["code"] = code
        if code_verifier is not None:
            form["code_verifier"] = code_verifier
        if extend_namespace is not None:
            form["extendNamespace"] = extend_namespace
        if extend_exp is not None:
            form["extend_exp"] = extend_exp
        if login_queue_ticket is not None:
            form["login_queue_ticket"] = login_queue_ticket
        if password is not None:
            form["password"] = password
        if redirect_uri is not None:
            form["redirect_uri"] = redirect_uri
        if refresh_token is not None:
            form["refresh_token"] = refresh_token
        if scope is not None:
            form["scope"] = scope
        if username is not None:
            form["username"] = username
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        http = response.ok
        if http.status_code == 202:
            return parse(
                http,
                lambda d: GrantTokenResult(
                    accepted=OauthmodelLoginQueueTicketResponse.from_dict(d)
                ),
            )
        return parse(
            http,
            lambda d: GrantTokenResult(
                ok=OauthmodelTokenWithDeviceCookieResponse.from_dict(d)
            ),
        )

    async def exchange_token(
        self,
        *,
        code: str,
        additional_data: str | None = None,
    ) -> Result[ExchangeTokenResult]:
        """Generates a target token by exchanging a one-time code

        Generates a target token by exchanging a one-time code. Requires Basic access authentication using a client ID and secret that matches the one used to request the code.

        Args:
            additional_data: Supplemental information passed to the login success event.
            code: Code from request target token response
        """
        builder = (
            self._sdk.raw()
            .post(self._sdk.config.base_url() + "/iam/v4/oauth/token/exchange")
            .with_bearer_token()
        )
        form: dict[str, Any] = {
            "code": code,
        }
        if additional_data is not None:
            form["additionalData"] = additional_data
        builder = builder.with_form_data(form)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        http = response.ok
        if http.status_code == 202:
            return parse(
                http,
                lambda d: ExchangeTokenResult(
                    accepted=OauthmodelLoginQueueTicketResponse.from_dict(d)
                ),
            )
        return parse(
            http, lambda d: ExchangeTokenResult(ok=OauthmodelTokenResponse.from_dict(d))
        )


class AdminOauth2Resource:
    """Admin oauth2 endpoints."""

    def __init__(self, sdk: AccelByteSDK) -> None:
        self._sdk = sdk

    async def get_platform_token(
        self,
        *,
        platform_id: str,
        user_id: str,
        platform_user_id: str | None = None,
        namespace: str | None = None,
    ) -> Result[OauthmodelTokenThirdPartyResponse]:
        """Retrieves a third-party platform token for a user

        Retrieves the third-party platform token for a user authenticated via that platform.
        When the user has not linked the requested platform in the game namespace, the service retrieves the token from the publisher namespace.
        Passing a platform group name or its member returns the same access token, usable across all platform members.
        When `platformUserId` is included, the service uses the platform user ID to retrieve the token.

        Notes:
        The third-party platform and platform group covered for this operation:
        - (psn) ps4web
        - (psn) ps4
        - (psn) ps5
        - epicgames
        - twitch
        - awscognito
        - amazon
        - eaorigin
        - snapchat
        - twitch
        - live

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [READ]

        Args:
            namespace: Game namespace
            platform_id: Third-party platform identifier
            user_id: AccelByte user ID
            platform_user_id: User identifier on the third-party platform
        """
        builder = (
            self._sdk.raw()
            .get(
                self._sdk.config.base_url()
                + "/iam/v3/oauth/admin/namespaces/{namespace}/users/{userId}/platforms/{platformId}/platformToken"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("platformId", platform_id)
            .with_path_param("userId", user_id)
        )
        if platform_user_id is not None:
            builder = builder.with_query_param("platformUserId", platform_user_id)
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return parse(response.ok, OauthmodelTokenThirdPartyResponse.from_dict)

    async def revoke_user(
        self,
        *,
        user_id: str,
        include_game_namespace: bool | None = None,
        namespace: str | None = None,
    ) -> Result[None]:
        """Revokes user's tokens

        Revokes all access tokens and refresh tokens for a user, issued before the revocation time.
        Use this to invalidate all tokens generated before a specific point in time.

        Required permission: ADMIN:NAMESPACE:{namespace}:USER:{userId} [UPDATE]

        Args:
            namespace: Game namespace
            user_id: AccelByte user ID
            include_game_namespace: This queryParameter only works when utilizing userID and namespace publisher. If true, the system will revoke all game account under the publisher account.
        """
        builder = (
            self._sdk.raw()
            .post(
                self._sdk.config.base_url()
                + "/iam/v3/oauth/admin/namespaces/{namespace}/users/{userId}/revoke"
            )
            .with_bearer_token()
            .with_path_param("namespace", namespace or self._sdk.config.namespace())
            .with_path_param("userId", user_id)
        )
        if include_game_namespace is not None:
            builder = builder.with_query_param(
                "includeGameNamespace", include_game_namespace
            )
        response = await send(builder)
        if response.is_err():
            return Result.failure(response.err)
        return Result.success(None)


@dataclass
class AuthenticateWithLinkResult:
    """Result of a login operation: ``ok`` on a 200, ``accepted`` (the login-queue ticket) on a 202."""

    ok: OauthmodelTokenResponse | None = None
    accepted: OauthmodelLoginQueueTicketResponse | None = None


@dataclass
class GenerateTokenForHeadlessAccountResult:
    """Result of a login operation: ``ok`` on a 200, ``accepted`` (the login-queue ticket) on a 202."""

    ok: OauthmodelTokenResponse | None = None
    accepted: OauthmodelLoginQueueTicketResponse | None = None


@dataclass
class VerifyMfaCodeResult:
    """Result of a login operation: ``ok`` on a 200, ``accepted`` (the login-queue ticket) on a 202."""

    ok: OauthmodelTokenResponse | None = None
    accepted: OauthmodelLoginQueueTicketResponse | None = None


@dataclass
class GrantByPlatformResult:
    """Result of a login operation: ``ok`` on a 200, ``accepted`` (the login-queue ticket) on a 202."""

    ok: OauthmodelTokenResponse | None = None
    accepted: OauthmodelLoginQueueTicketResponse | None = None


@dataclass
class LoginSimultaneousResult:
    """Result of a login operation: ``ok`` on a 200, ``accepted`` (the login-queue ticket) on a 202."""

    ok: OauthmodelTokenResponse | None = None
    accepted: OauthmodelLoginQueueTicketResponse | None = None


@dataclass
class GrantTokenResult:
    """Result of a login operation: ``ok`` on a 200, ``accepted`` (the login-queue ticket) on a 202."""

    ok: OauthmodelTokenWithDeviceCookieResponse | None = None
    accepted: OauthmodelLoginQueueTicketResponse | None = None


@dataclass
class ExchangeTokenResult:
    """Result of a login operation: ``ok`` on a 200, ``accepted`` (the login-queue ticket) on a 202."""

    ok: OauthmodelTokenResponse | None = None
    accepted: OauthmodelLoginQueueTicketResponse | None = None
