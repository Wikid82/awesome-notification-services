---
title: "Backspace"
description: "Self-hosted federated chat platform with voice, video and a REST API."
url: "https://backspacechat.com/"
docs_url: "https://github.com/TheZwiss/backspace/blob/main/docs/systems/api.md"
hosting: self-hosted
auth: "JWT Bearer Token"
license: "AGPL-3.0-only"
tags:
  - chat
  - self-hosted
  - federation
  - http-api
  - websocket
  - open-source
---

# Backspace

Backspace is a self-hosted, open-source chat platform structured around spaces, channels, roles and direct messages, with voice, video, screen sharing (via LiveKit) and server-to-server federation. Source is available under AGPL-3.0, with a commercial license option from the maintainer.

## Key features

- Spaces, text channels, role-based permissions and direct messages (1-on-1 and group)
- REST API (`POST /api/channels/:id/messages`, `POST /api/dm/:id/messages`) and WebSocket messaging
- Server-to-server federation with HMAC-authenticated requests between peered instances
- Voice, video and screen sharing with LiveKit
- Web, desktop (Electron/Flatpak) and installable mobile PWA clients

## Authentication and integration

API routes under `/api` require `Authorization: Bearer <jwt>` obtained from `POST /api/auth/login` or `POST /api/auth/register`. Tokens are signed with HS256 (`JWT_SECRET`, default 30-day expiry) and invalidated when the account password changes. Rate limits apply per client IP address (default global limit of 200 requests per minute).

Dedicated incoming webhooks and scoped bot or service accounts are not yet shipped — programmatic alerts currently send through a standard user account's JWT.

## Links

- [Official site](https://backspacechat.com/)
- [Source repository](https://github.com/TheZwiss/backspace)
- [REST API documentation](https://github.com/TheZwiss/backspace/blob/main/docs/systems/api.md)
