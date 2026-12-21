# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import pytest
import accelbyte_sdk.core as core
import accelbyte_sdk.core.interfaces as interfaces
import accelbyte_sdk.core.types as types
import accelbyte_sdk.core.logging as core_logging
import accelbyte_sdk.core.config as core_config


@pytest.mark.parametrize("package", [core, interfaces, types, core_config, core_logging])
def test_all_names_are_importable(package):
    for name in package.__all__:
        assert hasattr(package, name), f"{package.__name__} missing {name}"


def test_core_reexports_every_subpackage_name():
    assert set(core.__all__) == set(interfaces.__all__) | set(types.__all__)
