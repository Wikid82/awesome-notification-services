---
title: "Gorush"
description: "Push notification server for APNs and Firebase Cloud Messaging."
url: "https://github.com/appleboy/gorush"
docs_url: "https://github.com/appleboy/gorush#features"
hosting: self-hosted
auth: "None / Provider Credentials"
license: "MIT"
tags:
  - self-hosted
  - push
  - apns
  - fcm
  - open-source
---

# Gorush

Gorush is a push notification server written in Go that provides a single REST API for sending to iOS and Android devices.

## Key features

- Supports APNs, Firebase Cloud Messaging and Huawei Push
- REST API and gRPC interface
- Queue and retry handling
- Prometheus metrics
- Runs as a container or standalone binary

## Authentication and integration

Gorush is configured with the provider credentials of your own app (APNs keys, FCM credentials). Access to the API itself can be protected by your reverse proxy or network policy.

## Links

- [Official site](https://github.com/appleboy/gorush)
- [API / webhook documentation](https://github.com/appleboy/gorush#features)
