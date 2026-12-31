---
title: "ntfy"
description: "Simple HTTP-based pub-sub notification service."
url: "https://ntfy.sh/"
docs_url: "https://docs.ntfy.sh/publish/"
hosting: self-hosted
auth: "None / Access Token"
license: "Apache-2.0 OR GPL-2.0-only"
tags:
  - self-hosted
  - push
  - http
  - open-source
---

# ntfy

ntfy (pronounced "notify") is a pub-sub notification service that delivers messages to phones and desktops through plain HTTP requests. It can be self-hosted or used through the public ntfy.sh instance.

## Key features

- Publish with `PUT`/`POST` to a topic URL
- Android, iOS and web clients
- Priorities, tags, attachments and action buttons
- Optional access control with users and tokens
- UnifiedPush-compatible distributor

## Authentication and integration

Topics are public by default on the hosted instance, so topic names act as shared secrets unless access control is configured. Self-hosted servers can require basic auth or bearer access tokens.

## Links

- [Official site](https://ntfy.sh/)
- [API / webhook documentation](https://docs.ntfy.sh/publish/)
