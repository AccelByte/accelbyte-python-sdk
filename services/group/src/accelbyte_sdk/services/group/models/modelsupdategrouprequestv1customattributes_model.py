# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.

from __future__ import annotations
import json
from typing import Any


class ModelsUpdateGroupRequestV1CustomAttributes(dict):
    """Free-form JSON value with no fixed schema.

    Wraps an object value; ``from_dict`` returns any other JSON value
    (array, scalar, null) unchanged so no data is lost.
    """

    @classmethod
    def from_dict(cls, d: Any) -> Any:
        # Some services send a free-form value as a JSON-encoded string.
        # Decode it when it holds an object or array; any other string
        # (not JSON, or a plain scalar) is kept as is.
        if isinstance(d, str):
            try:
                decoded = json.loads(d)
            except ValueError:
                return d
            if not isinstance(decoded, (dict, list)):
                return d
            d = decoded
        if isinstance(d, dict):
            return cls(d)
        return d

    def to_dict(self) -> dict[str, Any]:
        return dict(self)
