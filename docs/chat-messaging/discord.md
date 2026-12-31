---
title: "Discord"
description: "Chat platform with incoming webhooks and a bot API."
url: "https://discord.com/"
docs_url: "https://discord.com/developers/docs/resources/webhook"
self_hosted: false
auth: "Webhook URL / Bot Token"
license: "Proprietary"
tags:
  - chat
  - webhook
  - bot
  - saas
---

# Discord

Discord is a hosted chat platform. Channels can receive notifications through incoming webhooks, and richer integrations are possible using bot applications.

## Key features

- Channel webhooks with embeds and attachments
- Bot API with a gateway and REST interface
- Per-webhook name and avatar override
- Rate limits applied per webhook and per route

## Authentication and integration

A webhook URL contains its own secret token and should be treated as a credential. Bots authenticate with a bot token created in the developer portal.

## Links

- [Official site](https://discord.com/)
- [API / webhook documentation](https://discord.com/developers/docs/resources/webhook)
