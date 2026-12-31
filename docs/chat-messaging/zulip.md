---
title: "Zulip"
description: "Open-source team chat organized around topic-based threads."
url: "https://zulip.com/"
docs_url: "https://zulip.com/api/"
self_hosted: optional
auth: "API Key / Bot Token"
license: "Apache-2.0"
tags:
  - chat
  - threaded
  - bot
  - open-source
---

# Zulip

Zulip is an open-source team chat application that organizes conversations into streams and topics. It can be self-hosted or used as a hosted service.

## Key features

- REST API for sending stream and direct messages
- Incoming webhook integrations for many services
- Bots with per-bot API keys
- Topic-based threading suits alert grouping

## Authentication and integration

Requests use HTTP basic auth with the bot's email and API key. Incoming webhook URLs embed an API key and stream parameter.

## Links

- [Official site](https://zulip.com/)
- [API / webhook documentation](https://zulip.com/api/)
