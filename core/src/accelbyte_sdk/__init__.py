# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

# Service packages (accelbyte-py-sdk-service-iam, ...) install their code under
# accelbyte_sdk.services from separate distributions. extend_path lets this
# package span every install location, including editable installs.
from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)

from accelbyte_sdk.core.client.accel_byte_sdk import AccelByteSDK  # noqa: E402

__all__ = ["AccelByteSDK"]
