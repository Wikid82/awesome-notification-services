---
title: "Gotify"
description: "Self-hosted server for sending and receiving messages in real time."
url: "https://gotify.net/"
docs_url: "https://gotify.net/docs/pushmsg"
hosting: self-hosted
auth: "API Token"
license: "MIT"
tags:
  - self-hosted
  - push
  - websocket
  - open-source
---

# Gotify

Gotify is a self-hosted notification server written in Go with a REST API for publishing and a WebSocket interface for receiving messages.

## Key features

- REST API for sending messages
- WebSocket stream for real-time delivery
- Web UI and Android client
- Per-application tokens and multiple users
- Message priorities and plugin support

## Authentication and integration

Each sending application is issued an application token, passed as a query parameter or the `X-Gotify-Key` header. Clients use separate client tokens.

## Links

- [Official site](https://gotify.net/)
- [API / webhook documentation](https://gotify.net/docs/pushmsg)
