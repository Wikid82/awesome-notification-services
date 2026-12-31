---
title: "Bark"
description: "iOS app that pushes notifications through a simple URL-based API."
url: "https://github.com/Finb/Bark"
docs_url: "https://bark.day.app/#/tutorial"
self_hosted: optional
auth: "Device Key"
license: "MIT"
tags:
  - push
  - mobile
  - ios
  - self-hosted
  - open-source
---

# Bark

Bark is an iOS notification app. Messages are sent by requesting a URL containing the device key, using either the public server or a self-hosted bark-server.

## Key features

- Simple GET and POST API
- Self-hostable server (`bark-server`)
- Groups, sounds, icons and URL actions
- Optional message encryption
- Time-sensitive and critical alert levels

## Authentication and integration

The app generates a device key that identifies the recipient. Self-hosted servers can additionally require basic authentication.

## Links

- [Official site](https://github.com/Finb/Bark)
- [API / webhook documentation](https://bark.day.app/#/tutorial)
