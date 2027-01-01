---
title: "UnifiedPush"
description: "Open protocol for decentralized push notification delivery."
url: "https://unifiedpush.org/"
docs_url: "https://unifiedpush.org/developers/spec/"
hosting: protocol
auth: "None / Endpoint URL"
license: "Apache-2.0"
tags:
  - self-hosted
  - push
  - protocol
  - android
  - open-source
---

# UnifiedPush

UnifiedPush is a set of specifications that let users choose how push notifications are delivered to their devices, instead of relying on a single vendor's push service.

## Key features

- Distributor model: users pick the push provider
- Application server pushes to an endpoint URL
- Compatible distributors include ntfy and others
- Designed for Android, with growing support elsewhere
- Web Push-based protocol for application servers

## Authentication and integration

The application receives a unique endpoint URL from the user's distributor and registers it with its server. The server then sends messages to that endpoint over HTTP.

## Links

- [Official site](https://unifiedpush.org/)
- [API / webhook documentation](https://unifiedpush.org/developers/spec/)
