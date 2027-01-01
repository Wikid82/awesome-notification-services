---
title: "Notifiarr"
description: "Hosted notification router with a companion client and passthrough webhooks."
url: "https://notifiarr.com/"
docs_url: "https://notifiarr.wiki/pages/integrations/passthrough/"
hosting: hosted
auth: "API Key"
license: "Proprietary"
tags:
  - router
  - webhook
  - discord
  - http-api
  - saas
---

# Notifiarr

Notifiarr is a hosted notification routing platform widely used with media, homelab and server stacks. The hosted backend formats and delivers alerts (primarily to Discord and connected integrations), paired with an open-source Go companion client (MIT-licensed) that runs locally to forward events and metrics.

## Key features

- Passthrough webhook endpoint (`POST https://notifiarr.com/api/v1/notification/passthrough/{api_key}`) for custom JSON alerts
- Option to update previous messages in place instead of posting new alerts
- Prebuilt integrations for Sonarr, Radarr, Lidarr, Plex, Jellyfin, Uptime Kuma, Fail2ban and others
- Self-hosted Go companion client exposing a local web UI and HTTP API (default port `5454`)
- Delivery tracking showing sent counts, last delivery time and status codes

## Authentication and integration

Passthrough webhooks authenticate using an API key generated from the user profile on `notifiarr.com`. Requests to the local companion client's HTTP API authenticate with the `X-API-Key` header. The hosted server platform itself is proprietary SaaS; the companion client source code is published under the MIT license.

## Links

- [Official site](https://notifiarr.com/)
- [Passthrough webhook documentation](https://notifiarr.wiki/pages/integrations/passthrough/)
- [Documentation wiki](https://notifiarr.wiki/)
- [Companion client repository](https://github.com/Notifiarr/notifiarr)
