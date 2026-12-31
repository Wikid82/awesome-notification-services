---
title: "Matrix"
description: "Open standard for decentralized, interoperable real-time communication."
url: "https://matrix.org/"
docs_url: "https://spec.matrix.org/latest/client-server-api/"
self_hosted: optional
auth: "Access Token"
license: "Apache-2.0"
tags:
  - chat
  - federated
  - protocol
  - open-source
---

# Matrix

Matrix is an open protocol for federated chat. Anyone can run a homeserver, and notifications can be sent to rooms through the client-server API or bridges.

## Key features

- Client-Server API for sending room events
- Federation between independent homeservers
- Optional end-to-end encryption
- Bots, bridges and webhook integrations
- Push gateway API for mobile notifications

## Authentication and integration

Sending requires an access token for a user or bot account that has joined the target room. Encrypted rooms need an E2EE-capable client library.

## Links

- [Official site](https://matrix.org/)
- [API / webhook documentation](https://spec.matrix.org/latest/client-server-api/)
