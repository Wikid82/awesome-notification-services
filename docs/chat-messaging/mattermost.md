---
title: "Mattermost"
description: "Open-core team collaboration platform with incoming webhooks."
url: "https://mattermost.com/"
docs_url: "https://developers.mattermost.com/integrate/webhooks/incoming/"
self_hosted: optional
auth: "Webhook URL / Bot Token"
license: "AGPL-3.0-only"
tags:
  - chat
  - webhook
  - bot
  - self-hosted
---

# Mattermost

Mattermost is a team messaging platform that can be self-hosted or used as a cloud service. It supports incoming webhooks and a REST API.

## Key features

- Incoming webhooks with Slack-compatible payloads
- REST API and bot accounts
- Self-hosted or cloud deployment
- Slash commands and outgoing webhooks

## Authentication and integration

Incoming webhooks are created per channel by an administrator. Bot accounts use personal access tokens. Mattermost, Inc. distributes compiled builds under the MIT license. The source is available under AGPL-3.0 or a commercial license, and code under `server/enterprise` uses the source-available Mattermost Enterprise license, which requires a subscription for production use. See the [licensing policy](https://github.com/mattermost/mattermost/blob/master/LICENSE.txt).

## Links

- [Official site](https://mattermost.com/)
- [API / webhook documentation](https://developers.mattermost.com/integrate/webhooks/incoming/)
