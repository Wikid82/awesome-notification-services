---
title: "Pinglet"
description: "Hosted push service that turns HTTP requests into native iOS and Android alerts."
url: "https://pinglet.dev/"
docs_url: "https://pinglet.dev/docs/api-reference/"
hosting: hosted
auth: "API Token"
license: "Proprietary"
tags:
  - push
  - mobile
  - saas
  - http-api
  - webhook
  - heartbeat
---

# Pinglet

Pinglet is a hosted push notification service operated by Bitnix Limited. Sending an HTTP `POST` request to a topic endpoint delivers a native push notification to iOS and Android devices subscribed to that topic.

## Key features

- Publish endpoints addressed by topic name (`/{ns}/{topic}`) or generated key (`/v1/{ns}/{topic-key}/publish`)
- Built-in payload rewriting (`?rewrite=alertmanager`, `uptimekuma`, `komodo`)
- Heartbeat topics for missed check-in alerts
- Topic subscription via share link or QR code with no recipient account required
- Public message history API and server-sent events (`/events`) feed
- Priority levels, message levels, custom metadata and per-device muting
- Free Solo tier and paid Pro tier

## Authentication and integration

Publishing and topic creation authenticate with `Authorization: Bearer <key>` using per-namespace keys created in the web dashboard (`publish` or `admin` scope). Keys are shown once at creation, stored server-side as SHA-256 hashes, and can be revoked immediately. Subscribing and reading topic feeds use the topic's generated key without requiring an account.

## Links

- [Official site](https://pinglet.dev/)
- [API reference](https://pinglet.dev/docs/api-reference/)
- [Publishing guide](https://pinglet.dev/docs/publishing/)
