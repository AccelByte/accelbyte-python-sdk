# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.

import json
from pathlib import Path
from accelbyte_sdk.core.config.in_memory_settings import IDENTITY_KEYS, InMemorySettings, known_setting_keys
from accelbyte_sdk.core.types.enums import ErrorKind
from accelbyte_sdk.core.types.error_context import ErrorContext
from accelbyte_sdk.core.types.result import AccelByteError


def _search_dirs() -> list[Path]:
    # Resolved per call so a chdir after import is honoured.
    return [Path.cwd(), Path.home() / ".accelbyte"]


def _find_file(name: str, base_path: str | None) -> Path | None:
    dirs = [Path(base_path)] if base_path else _search_dirs()
    for d in dirs:
        p = d / name
        if p.exists():
            return p
    return None


def _load_json(path: Path | None) -> dict:
    if path is None:
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
        raise AccelByteError(ErrorContext(
            ErrorKind.CONFIG_ERROR,
            f"Failed to load config file {path}: {e}",
            cause=e,
        )) from e
    if not isinstance(data, dict):
        raise AccelByteError(ErrorContext(
            ErrorKind.CONFIG_ERROR,
            f"Config file {path} must contain a JSON object, got {type(data).__name__}",
        ))
    return data


ENV_SLOTS = frozenset({
    "default", "development", "certification", "production", "sandbox", "qa", "integration",
})


def _merge_env_slot(data: dict, env: str) -> dict:
    """Settings-Spec multi-environment merge: active slot wins over ``default``.

    Top-level keys that are not slot names are part of the base, so a file with
    no slot keys is treated entirely as ``default``.
    """
    slots = ENV_SLOTS | {env}
    base = {k: v for k, v in data.items() if k not in slots}
    for slot in ("default", env):
        part = data.get(slot)
        if isinstance(part, dict):
            base.update(part)
    return base


def build_from_json(
    base_path: str | None = None,
    _env_overrides: dict | None = None,
    oauth_platform: str | None = None,
    **kwargs,
) -> InMemorySettings:
    """Load JSON config + OAuth files and build settings.

    The active slot is ``_env_overrides["environment"]`` (env var / CLI arg), else
    the ``environment`` kwarg, else ``default``. ``oauth_platform`` (e.g. ``"steam"``)
    prefers ``accelbyte_sdk_oauth_<platform>.json`` and falls back to the plain file.
    """
    overrides = _env_overrides or {}
    env = overrides.get("environment") or kwargs.get("environment") or "default"
    cfg_path = _find_file("accelbyte_sdk_config.json", base_path)
    oauth_path = None
    if oauth_platform:
        oauth_path = _find_file(f"accelbyte_sdk_oauth_{oauth_platform}.json", base_path)
    if oauth_path is None:
        oauth_path = _find_file("accelbyte_sdk_oauth.json", base_path)
    cfg_data = _merge_env_slot(_load_json(cfg_path), env)
    oauth_data = _merge_env_slot(_load_json(oauth_path), env)
    merged = {**cfg_data, **oauth_data, **kwargs, **overrides, "environment": env}
    # An explicit typed options= object wins over flat option keys from files/env.
    if kwargs.get("options") is not None:
        flat = known_setting_keys() - {"service_urls"} - set(IDENTITY_KEYS)
        merged = {k: v for k, v in merged.items() if k not in flat or k in kwargs}
    settings = InMemorySettings(**merged)

    def _resolve(new_env: str) -> InMemorySettings:
        # Explicit set_environment beats AB_ENVIRONMENT / -ABenvironment; every other
        # env var / CLI value still wins over the new slot.
        rest = {k: v for k, v in overrides.items() if k != "environment"}
        return build_from_json(base_path, rest, oauth_platform, **{**kwargs, "environment": new_env})

    settings._slot_resolver = _resolve
    return settings
