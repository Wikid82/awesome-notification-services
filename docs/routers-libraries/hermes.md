---
title: "Hermes"
description: "Go notification library with SSRF-safe delivery and retries."
url: "https://github.com/StyxWorks/hermes"
docs_url: "https://styxworks.github.io/hermes/"
self_hosted: true
auth: "Provider Credentials"
license: "MIT"
tags:
  - router
  - library
  - go
  - open-source
---

# Hermes

Hermes is a Go library that sends alerts through one `Sender` interface to chat platforms, push services, webhooks and email. HTTP-based providers share SSRF-checked outbound dispatch with retries.

## Key features

- Providers for Discord, Slack, Telegram, email, ntfy, Gotify, Pushover and webhooks
- SSRF-checked outbound HTTP delivery
- Retry handling
- Installed with `go get github.com/styxworks/hermes`

## Authentication and integration

Each provider is configured with that service's own credentials, supplied by the embedding application. Disclosure: Hermes was written by the maintainer of this list.

## Links

- [Official site](https://github.com/StyxWorks/hermes)
- [API / webhook documentation](https://styxworks.github.io/hermes/)
