# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import os
from accelbyte_sdk.core.interfaces import ConfigProvider
from accelbyte_sdk.core.config.json_config_provider import build_from_json
from accelbyte_sdk.core.config.env_var_config_provider import EnvVarConfigProvider
from accelbyte_sdk.core.config.cli_arg_config_provider import CliArgConfigProvider, _parse_argv
from accelbyte_sdk.core.config.in_memory_settings import known_setting_keys


def _read_env_vars() -> dict:
    """``AB_<UPPER_SNAKE>`` for every settings key (string values; settings coerce)."""
    result = {}
    for key in known_setting_keys() - {"service_urls"}:
        name = f"AB_{key.upper()}"
        if name in os.environ:
            result[key] = os.environ[name]
    return result


def build_config_provider(**kwargs) -> ConfigProvider:
    env_overrides = {**_read_env_vars(), **_parse_argv()}
    base = build_from_json(_env_overrides=env_overrides, **kwargs)
    with_env = EnvVarConfigProvider(base)
    with_cli = CliArgConfigProvider(with_env)
    return with_cli
