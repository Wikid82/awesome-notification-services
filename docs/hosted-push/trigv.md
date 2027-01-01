---
title: "Trigv"
description: "Hosted push alert service sending events to iOS and Android via HTTP API."
url: "https://trigv.com/"
docs_url: "https://trigv.com/docs/api/"
hosting: hosted
auth: "API Token"
license: "Proprietary"
tags:
  - push
  - mobile
  - saas
  - http-api
  - webhook
---

# Trigv

Trigv is a hosted push notification service that turns HTTP `POST` events into alerts on iOS and Android devices, organized by workspace channels.

## Key features

- Single JSON ingest endpoint (`POST https://api.trigv.com/v1/events`) returning `202 Accepted`
- Workspace channels, severity levels, `time_sensitive` delivery urgency, URLs and image attachments
- Idempotency key support to prevent duplicate event delivery
- Connection test endpoint (`GET /v1/connection`) for workflow integrations
- Official SDKs (JavaScript, Python, PHP, Go, Ruby), CLI, inbound webhooks and OpenAPI spec

## Authentication and integration

Ingest requests authenticate with a workspace API key (`Authorization: Bearer trgv_...`) created in the dashboard with `events:write` scope. Keys are shown once on creation or rotation and stored hashed server-side. Include `Accept: application/json` to ensure JSON error responses.

Event ingestion is rate-limited to 60 requests per minute per workspace (with `Retry-After` on `429` and `503` responses); `GET /v1/connection` has a separate limit of 120 requests per minute per API key.

## Links

- [Official site](https://trigv.com/)
- [API documentation](https://trigv.com/docs/api/)
- [Docs home](https://trigv.com/docs/)
