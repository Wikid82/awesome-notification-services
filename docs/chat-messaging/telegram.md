---
title: "Telegram"
description: "Messaging platform with a free HTTP Bot API."
url: "https://telegram.org/"
docs_url: "https://core.telegram.org/bots/api"
self_hosted: false
auth: "Bot Token"
license: "Proprietary"
tags:
  - chat
  - bot
  - http-api
  - saas
---

# Telegram

Telegram is a cloud-based messaging service. Its Bot API is an HTTP interface commonly used to deliver alerts to users, groups and channels.

## Key features

- `sendMessage` and related methods over HTTPS
- Users, groups and channels as targets
- Markdown and HTML formatting
- Inline keyboards, files and media
- Long polling or webhook updates

## Authentication and integration

Create a bot through BotFather to obtain a token. Messages are sent to a numeric chat ID, and a user must typically start the bot before it can message them.

## Links

- [Official site](https://telegram.org/)
- [API / webhook documentation](https://core.telegram.org/bots/api)
