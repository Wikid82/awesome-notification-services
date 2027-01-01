---
title: "AMQP"
description: "Open wire-level messaging protocol for queued and brokered alert delivery."
url: "https://www.amqp.org/"
docs_url: "https://docs.oasis-open.org/amqp/core/v1.0/os/amqp-core-overview-v1.0-os.html"
hosting: protocol
auth: "SASL / TLS Client Cert"
license: "Open Standard (OASIS / ISO)"
tags:
  - protocol
  - broker
  - queue
  - pubsub
  - tls
  - open-standard
---

# AMQP

AMQP (Advanced Message Queuing Protocol) is an OASIS-standardized binary wire protocol for passing messages between applications and message brokers. Alerting systems and notification pipelines use AMQP brokers to queue, route and reliably fan out alert events to downstream consumers.

## Key features

- Standardized binary wire protocol (AMQP 1.0, plus widespread legacy AMQP 0-9-1 support in brokers)
- Queued and publish-subscribe message routing with durable storage and acknowledgements
- Flow control, message TTL, priority headers and dead-letter handling (broker-dependent)
- Standard TCP transports (`5672` plaintext, `5671` TLS)
- Interoperable client libraries across major programming languages

## Authentication and integration

AMQP 1.0 authenticates connections via SASL mechanisms (commonly `PLAIN`, `EXTERNAL` with mutual TLS client certificates, or token-based mechanisms) over TLS on port `5671`. Authorization and queue/topic permissions are configured on the broker.

Producers publish alert payloads (commonly JSON) to a queue, topic or exchange address, and workers consume them with explicit settlement/acknowledgement to control delivery guarantees.

## Links

- [Official site](https://www.amqp.org/)
- [AMQP 1.0 Core Overview (OASIS)](https://docs.oasis-open.org/amqp/core/v1.0/os/amqp-core-overview-v1.0-os.html)
