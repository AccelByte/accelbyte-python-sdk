# Copyright (c) 2026 AccelByte Inc.
# Licensed under the MIT License. See the LICENSE.md file in the repository root for details.
# Code generated. DO NOT EDIT.


class DshubMsgTypes:
    # Requests (client → server)

    # Responses (server → client, correlated by id)

    # Notifications (server → client, unsolicited)
    CONNECTED_NOTIF = "DSHUB_CONNECTED"
    DISCONNECTED_NOTIF = "DSHUB_DISCONNECTED"
    SERVER_CLAIMED_NOTIF = "serverClaimed"
    BACKFILL_PROPOSAL_NOTIF = "BACKFILL_PROPOSAL"
    SESSION_MEMBER_CHANGED_NOTIF = "SESSION_MEMBER_CHANGED"
    SESSION_ENDED_NOTIF = "SESSION_ENDED_NOTIF"
    SESSION_SERVER_SECRET_NOTIF = "SESSION_SERVER_SECRET"
    BACKFILL_TICKET_EXPIRE_NOTIF = "BACKFILL_TICKET_EXPIRE"
