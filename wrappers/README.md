# accelbyte-py-sdk-wrappers

AccelByte Python SDK v2 wrapper layer: handwritten helpers above the generated services.

Part of the modular [AccelByte Python SDK](https://github.com/AccelByte/accelbyte-python-sdk). Handwritten helpers for login and logout and for the managed WebSocket services. Import them from `accelbyte_sdk.wrappers`. Core, IAM and Basic are installed with it.

## Install

```bash
pip install accelbyte-py-sdk-wrappers
```

or, in a [uv](https://docs.astral.sh/uv/) project:

```bash
uv add accelbyte-py-sdk-wrappers
```

Requires Python 3.10 or later.

## Documentation

See the [README](https://github.com/AccelByte/accelbyte-python-sdk#readme) and the [docs](https://github.com/AccelByte/accelbyte-python-sdk/tree/main/docs).

> Still on a 0.x release? 0.x is no longer maintained. Pin `accelbyte-py-sdk-core<1` so that
> your install does not pick up version 1.
