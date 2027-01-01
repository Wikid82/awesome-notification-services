---
title: "HTTP / Webhook"
description: "Generic HTTP requests and webhooks supporting JSON, form, XML or plain text."
url: "https://datatracker.ietf.org/doc/html/rfc9110"
docs_url: "https://developer.mozilla.org/en-US/docs/Web/HTTP"
hosting: protocol
auth: "Bearer / Basic / Header / HMAC"
license: "Open Standard (IETF)"
tags:
  - protocol
  - http
  - webhook
  - json
  - form
  - xml
---

# HTTP / Webhook

Generic HTTP webhooks deliver notifications by sending standard HTTP/HTTPS requests (`POST`, `PUT` or `GET`) to a target endpoint URL. Most notification routers, monitoring tools and alerting pipelines support generic HTTP targets using JSON, form-encoded, XML or plain-text payloads.

## Key features

- Works with any HTTP/HTTPS endpoint over standard methods (`POST`, `PUT`, `GET`)
- Supports common payload formats: `application/json`, `application/x-www-form-urlencoded`, `application/xml` and `text/plain`
- Custom request headers and configurable status code handling (typically treating `2xx` as delivered)
- Retry and backoff handling for transient `429` and `5xx` responses, plus optional idempotency keys
- Can be paired with HMAC payload signatures (such as the Standard Webhooks convention) for integrity checks

## Authentication and integration

Generic HTTP targets do not mandate a single authentication scheme. Common patterns include `Authorization: Bearer <token>`, HTTP Basic authentication, custom API key headers, or secret URL paths treated as credentials. When authenticating webhook senders, receivers commonly verify an HMAC-SHA256 signature computed over the raw request body and a timestamp header to limit replay attacks.

For outbound integrations accepting user-supplied webhook URLs, senders should enforce timeouts, restrict schemes to `https://` where possible, and guard against server-side request forgery (SSRF) by blocking loopback and private IP ranges unless explicitly allowed.

## Links

- [RFC 9110 — HTTP Semantics](https://datatracker.ietf.org/doc/html/rfc9110)
- [RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format](https://datatracker.ietf.org/doc/html/rfc8259)
- [MDN HTTP documentation](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- [Standard Webhooks specification](https://www.standardwebhooks.com/)
