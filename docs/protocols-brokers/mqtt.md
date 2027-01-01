---
title: "MQTT"
description: "Lightweight publish-subscribe messaging protocol for brokers and alerts."
url: "https://mqtt.org/"
docs_url: "https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html"
hosting: protocol
auth: "Username / Password / TLS Client Cert"
license: "Open Standard (OASIS / ISO)"
tags:
  - protocol
  - broker
  - pubsub
  - iot
  - tls
  - open-standard
---

# MQTT

MQTT is an OASIS-standardized publish-subscribe messaging protocol designed for constrained devices and low-bandwidth networks. Clients publish alert payloads to hierarchical topics on an MQTT broker, which fans messages out to subscribed clients and automation tools.

## Key features

- Publish-subscribe routing over hierarchical, wildcard-matchable topics
- Three quality-of-service levels (`QoS 0`, `1` and `2`) for delivery guarantees
- Retained messages, persistent sessions and Last Will and Testament (LWT) alerts
- Standard TCP transports (`1883` plaintext, `8883` TLS) and WebSocket support
- MQTT 5.0 adds message expiry, user properties and reason codes

## Authentication and integration

Authentication is enforced by the broker rather than a single fixed SaaS scheme. Common configurations include username and password credentials in the `CONNECT` packet, mutual TLS (mTLS) client certificates, and per-topic access control lists (ACLs).

Publishers and subscribers typically connect over TLS on port `8883` using standard MQTT client libraries across languages, CLI tools, and self-hosted brokers.

## Links

- [Official site](https://mqtt.org/)
- [MQTT 5.0 specification (OASIS)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html)
