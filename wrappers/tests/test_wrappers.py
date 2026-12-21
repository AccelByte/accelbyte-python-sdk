# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

from accelbyte_sdk import AccelByteSDK
from accelbyte_sdk.wrappers import Wrappers
from accelbyte_sdk.wrappers.iam import IamWrapper
from accelbyte_sdk.wrappers.iam.oauth2 import OAuth2Wrapper


async def test_iam_and_oauth2_are_cached():
    async with AccelByteSDK(
        base_url="https://demo.accelbyte.io", client_id="cid", client_secret="csec", namespace="ns"
    ) as sdk:
        wrappers = Wrappers(sdk)

        assert isinstance(wrappers.iam, IamWrapper)
        assert wrappers.iam is wrappers.iam
        assert isinstance(wrappers.iam.oauth2, OAuth2Wrapper)
        assert wrappers.iam.oauth2 is wrappers.iam.oauth2


async def test_one_token_listener_per_wrapper():
    async with AccelByteSDK(
        base_url="https://demo.accelbyte.io", client_id="cid", client_secret="csec", namespace="ns"
    ) as sdk:
        wrappers = Wrappers(sdk)
        wrappers.iam.oauth2
        wrappers.iam.oauth2

        assert len(sdk.credentials._listeners) == 1
