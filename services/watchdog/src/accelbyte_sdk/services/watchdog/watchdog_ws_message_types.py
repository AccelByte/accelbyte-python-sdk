# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.


class WatchdogMsgTypes:
    # Requests (client → server)
    READY_REQUEST = "ready"
    HEARTBEAT_REQUEST = "heartbeat"
    CLAIM_REQUEST = "claim"
    RESET_SESSION_TIMEOUT_REQUEST = "reset_session_timeout"

    # Responses (server → client, correlated by id)

    # Notifications (server → client, unsolicited)
    DRAIN_NOTIF = "drain"
