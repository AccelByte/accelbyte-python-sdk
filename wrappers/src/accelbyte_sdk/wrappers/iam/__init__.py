# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

"""Handwritten IAM wrappers: ``IamWrapper`` and the login orchestration ``OAuth2Wrapper``."""

from __future__ import annotations

from functools import cached_property
from typing import TYPE_CHECKING, Any

from .oauth2 import _DEFAULT_VALIDATOR, OAuth2Wrapper, QueueUpdate
from .token_validator import create_iam_token_validator

if TYPE_CHECKING:
    from accelbyte_sdk import AccelByteSDK


class IamWrapper:
    """Handwritten IAM wrappers. The generated IAM service stays available as ``Iam(sdk)``."""

    def __init__(self, sdk: AccelByteSDK, *, jwt_validator: Any = _DEFAULT_VALIDATOR) -> None:
        self._sdk = sdk
        self._jwt_validator = jwt_validator

    @cached_property
    def oauth2(self) -> OAuth2Wrapper:
        """The login wrapper, created on first access and cached on this object.

        Cached because creating an ``OAuth2Wrapper`` registers a token listener on
        ``sdk.credentials``.
        """
        return OAuth2Wrapper(self._sdk, jwt_validator=self._jwt_validator)


__all__ = ["IamWrapper", "OAuth2Wrapper", "QueueUpdate", "create_iam_token_validator"]
