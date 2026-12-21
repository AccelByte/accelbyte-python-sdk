# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
from dataclasses import dataclass
from typing import Any

from .accountcommonnetflixcertificates_model import AccountcommonNetflixCertificates
from .accountcommonregistereddomain_model import AccountcommonRegisteredDomain


@dataclass(kw_only=True)
class ModelThirdPartyLoginPlatformCredentialRequest:
    """Platform credentials and endpoints for a third-party login integration."""

    acsurl: str
    """Assertion Consumer Service URL where the identity provider redirects with its authentication response."""
    aws_cognito_region: str
    """AWS region where the Cognito user pool resides."""
    aws_cognito_user_pool: str
    """AWSCognitoUserPool is aws cognito user pool id"""
    allowed_clients: list[str] | None = None
    """Allowed clients that can show this login method"""
    app_id: str
    """Application ID registered with the third-party platform."""
    app_ids: list[str] | None = None
    """Allowlist of platform application IDs permitted to authenticate into this namespace. Accepted only for a platform that authenticates its ticket against an application ID, which today means steam alone, and only while EnableMultipleAppIds is true - where it must be non-empty and must contain AppId."""
    authorization_endpoint: str
    """Authorization URL for obtaining an authorization code from the third-party platform."""
    client_id: str
    """OAuth client ID for the third-party platform."""
    empty_str_field_list: list[str] | None = None
    """Specify which string fields need set empty value."""
    enable_multiple_app_ids: bool | None = None
    """Whether this credential accepts more than one platform application ID. Can be enabled only for a platform that authenticates its ticket against one, which today means steam alone. While false the namespace authenticates against AppId alone."""
    enable_server_license_validation: bool | None = None
    """A flag indicates whether enable server license validation"""
    environment: str
    """Deployment environment for the platform integration."""
    ext: dict[str, Any] | None = None
    """Arbitrary JSON metadata. Not interpreted by IAM and has no schema; max 5120 bytes once serialized, otherwise 400. Replaces the stored object entirely: omit to leave it unchanged, send {} to clear it. To change one key, read the credential first and send the merged object back, otherwise keys written by another client are dropped. Example: {'appIdNames':{'480':'Main','730':'Demo'}}"""
    federation_metadata_url: str
    """URL of the identity provider federation metadata used to establish a trust relationship."""
    generic_oauth_flow: bool
    """Whether this integration uses the generic OAuth/OpenID Connect flow."""
    include_puid: bool | None = None
    """A flag indicates whether need to include puid in access token claim"""
    is_active: bool | None = None
    """Whether this platform integration is currently active."""
    issuer: str
    """Issuer of 3rd party identity provider. Used for generic oauth flow."""
    jwks_endpoint: str
    """JWKS URL for validating the third-party user ID token."""
    key_id: str
    """Apple key id"""
    logo_url: str | None = None
    """Login method logo url"""
    netflix_certificates: AccountcommonNetflixCertificates
    """JSON object containing credentials for Netflix platform integration."""
    organization_id: str
    """Organization ID for the third-party platform account."""
    platform_name: str
    """Display name of the third-party platform."""
    private_key: str | None = None
    """Private key used to decrypt JWT token"""
    redirect_uri: str
    """URI to redirect the user to after third-party authentication."""
    registered_domains: list[AccountcommonRegisteredDomain]
    """Domains allowed to create users and grant roles."""
    relying_party: str | None = None
    """Xbox relying party"""
    sandbox_id: str | None = None
    """Sandbox environment identifier for the platform integration."""
    secret: str
    """Client secret for authenticating with the third-party platform."""
    team_id: str
    """Apple team id"""
    token_authentication_type: str
    """Token type used to authenticate the third-party user in the generic OAuth flow. Valid values: idToken, code, bearerToken."""
    token_claims_mapping: dict[str, str] | None = None
    """JSON object mapping how to retrieve values from ID token claims or userinfo responses. Allowed fields: userIdentity, name, email, avatarUrl."""
    token_endpoint: str
    """URL used to exchange an authorization code for a token."""
    user_info_endpoint: str
    """URL used to retrieve the third-party user profile using their access token."""
    user_info_http_method: str
    """HTTP method used to call the user info URL."""
    google_admin_console_key: str | None = None
    """Google Admin Console service account key for Google Workspace integration."""
    scopes: list[str] | None = None
    """Scopes for generic OAuth Authorization code flow. Default is [openid, profile, email]"""

    @classmethod
    def from_dict(
        cls, d: dict[str, Any]
    ) -> "ModelThirdPartyLoginPlatformCredentialRequest":
        return cls(
            acsurl=d.get("ACSURL"),
            aws_cognito_region=d.get("AWSCognitoRegion"),
            aws_cognito_user_pool=d.get("AWSCognitoUserPool"),
            allowed_clients=d.get("AllowedClients", []),
            app_id=d.get("AppId"),
            app_ids=d.get("AppIds", []),
            authorization_endpoint=d.get("AuthorizationEndpoint"),
            client_id=d.get("ClientId"),
            empty_str_field_list=d.get("EmptyStrFieldList", []),
            enable_multiple_app_ids=d.get("EnableMultipleAppIds"),
            enable_server_license_validation=d.get("EnableServerLicenseValidation"),
            environment=d.get("Environment"),
            ext=d.get("Ext"),
            federation_metadata_url=d.get("FederationMetadataURL"),
            generic_oauth_flow=d.get("GenericOauthFlow"),
            include_puid=d.get("IncludePUID"),
            is_active=d.get("IsActive"),
            issuer=d.get("Issuer"),
            jwks_endpoint=d.get("JWKSEndpoint"),
            key_id=d.get("KeyID"),
            logo_url=d.get("LogoURL"),
            netflix_certificates=AccountcommonNetflixCertificates.from_dict(
                d["NetflixCertificates"]
            )
            if d.get("NetflixCertificates")
            else None,
            organization_id=d.get("OrganizationId"),
            platform_name=d.get("PlatformName"),
            private_key=d.get("PrivateKey"),
            redirect_uri=d.get("RedirectUri"),
            registered_domains=[
                AccountcommonRegisteredDomain.from_dict(x)
                for x in d.get("RegisteredDomains") or []
            ],
            relying_party=d.get("RelyingParty"),
            sandbox_id=d.get("SandboxId"),
            secret=d.get("Secret"),
            team_id=d.get("TeamID"),
            token_authentication_type=d.get("TokenAuthenticationType"),
            token_claims_mapping=d.get("TokenClaimsMapping"),
            token_endpoint=d.get("TokenEndpoint"),
            user_info_endpoint=d.get("UserInfoEndpoint"),
            user_info_http_method=d.get("UserInfoHTTPMethod"),
            google_admin_console_key=d.get("googleAdminConsoleKey"),
            scopes=d.get("scopes", []),
        )

    def to_dict(self) -> dict[str, Any]:
        out: dict[str, Any] = {}
        if self.acsurl is not None:
            out["ACSURL"] = self.acsurl
        if self.aws_cognito_region is not None:
            out["AWSCognitoRegion"] = self.aws_cognito_region
        if self.aws_cognito_user_pool is not None:
            out["AWSCognitoUserPool"] = self.aws_cognito_user_pool
        if self.allowed_clients is not None:
            out["AllowedClients"] = self.allowed_clients
        if self.app_id is not None:
            out["AppId"] = self.app_id
        if self.app_ids is not None:
            out["AppIds"] = self.app_ids
        if self.authorization_endpoint is not None:
            out["AuthorizationEndpoint"] = self.authorization_endpoint
        if self.client_id is not None:
            out["ClientId"] = self.client_id
        if self.empty_str_field_list is not None:
            out["EmptyStrFieldList"] = self.empty_str_field_list
        if self.enable_multiple_app_ids is not None:
            out["EnableMultipleAppIds"] = self.enable_multiple_app_ids
        if self.enable_server_license_validation is not None:
            out["EnableServerLicenseValidation"] = self.enable_server_license_validation
        if self.environment is not None:
            out["Environment"] = self.environment
        if self.ext is not None:
            out["Ext"] = self.ext
        if self.federation_metadata_url is not None:
            out["FederationMetadataURL"] = self.federation_metadata_url
        if self.generic_oauth_flow is not None:
            out["GenericOauthFlow"] = self.generic_oauth_flow
        if self.include_puid is not None:
            out["IncludePUID"] = self.include_puid
        if self.is_active is not None:
            out["IsActive"] = self.is_active
        if self.issuer is not None:
            out["Issuer"] = self.issuer
        if self.jwks_endpoint is not None:
            out["JWKSEndpoint"] = self.jwks_endpoint
        if self.key_id is not None:
            out["KeyID"] = self.key_id
        if self.logo_url is not None:
            out["LogoURL"] = self.logo_url
        if self.netflix_certificates is not None:
            out["NetflixCertificates"] = self.netflix_certificates.to_dict()
        if self.organization_id is not None:
            out["OrganizationId"] = self.organization_id
        if self.platform_name is not None:
            out["PlatformName"] = self.platform_name
        if self.private_key is not None:
            out["PrivateKey"] = self.private_key
        if self.redirect_uri is not None:
            out["RedirectUri"] = self.redirect_uri
        if self.registered_domains is not None:
            out["RegisteredDomains"] = [x.to_dict() for x in self.registered_domains]
        if self.relying_party is not None:
            out["RelyingParty"] = self.relying_party
        if self.sandbox_id is not None:
            out["SandboxId"] = self.sandbox_id
        if self.secret is not None:
            out["Secret"] = self.secret
        if self.team_id is not None:
            out["TeamID"] = self.team_id
        if self.token_authentication_type is not None:
            out["TokenAuthenticationType"] = self.token_authentication_type
        if self.token_claims_mapping is not None:
            out["TokenClaimsMapping"] = self.token_claims_mapping
        if self.token_endpoint is not None:
            out["TokenEndpoint"] = self.token_endpoint
        if self.user_info_endpoint is not None:
            out["UserInfoEndpoint"] = self.user_info_endpoint
        if self.user_info_http_method is not None:
            out["UserInfoHTTPMethod"] = self.user_info_http_method
        if self.google_admin_console_key is not None:
            out["googleAdminConsoleKey"] = self.google_admin_console_key
        if self.scopes is not None:
            out["scopes"] = self.scopes
        return out
