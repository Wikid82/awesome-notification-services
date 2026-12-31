---
title: "WebPush (VAPID)"
description: "Open HTTP standard for encrypted push notifications to browsers and apps."
url: "https://www.w3.org/TR/push-api/"
docs_url: "https://datatracker.ietf.org/doc/html/rfc8030"
hosting: protocol
auth: "VAPID (ES256 JWT)"
license: "Open Standard (IETF / W3C)"
tags:
  - protocol
  - push
  - web
  - vapid
  - encryption
  - open-standard
---

# WebPush (VAPID)

Web Push is an open protocol defined by IETF RFCs and the W3C Push API that lets application servers deliver encrypted push notifications to web browsers and compatible clients through a user's browser vendor push service. It is the underlying wire protocol used by browsers and also adapted by standards such as UnifiedPush.

## Key features

- Standardized HTTP `POST` delivery to a per-subscription endpoint URL (RFC 8030)
- Required `TTL` header plus optional `Urgency` and `Topic` replacement headers
- End-to-end payload encryption using `aes128gcm` with ECDH P-256 (RFC 8291)
- Sender identification with Voluntary Application Server Identification (VAPID, RFC 8292)
- Supported natively across major desktop and mobile browsers via Service Workers

## Authentication and integration

A client subscribes through the browser's `PushManager.subscribe()` API, optionally binding the server's public P-256 VAPID key (`applicationServerKey`), and returns a subscription object containing the endpoint URL, `p256dh` public key and `auth` secret.

To send a notification, the application server encrypts the payload (RFC 8291), signs a short-lived ES256 JWT with its private VAPID key (`aud` set to the push service origin, `exp` at most 24 hours ahead, and `sub` set to a `mailto:` or `https:` contact URI), and sends an HTTP `POST` request with `Authorization: vapid t=<jwt>, k=<public-key>` and `Content-Encoding: aes128gcm`.

## Links

- [W3C Push API specification](https://www.w3.org/TR/push-api/)
- [RFC 8030 — Generic Event Delivery Using HTTP Push](https://datatracker.ietf.org/doc/html/rfc8030)
- [RFC 8291 — Message Encryption for Web Push](https://datatracker.ietf.org/doc/html/rfc8291)
- [RFC 8292 — VAPID for Web Push](https://datatracker.ietf.org/doc/html/rfc8292)
- [MDN Push API guide](https://developer.mozilla.org/en-US/docs/Web/API/Push_API)
