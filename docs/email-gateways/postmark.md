---
title: "Postmark"
description: "Transactional email service focused on delivery speed."
url: "https://postmarkapp.com/"
docs_url: "https://postmarkapp.com/developer"
self_hosted: false
auth: "API Token / SMTP"
license: "Proprietary"
tags:
  - email
  - transactional
  - saas
  - smtp
---

# Postmark

Postmark is a hosted service for transactional email with separate message streams for transactional and broadcast mail.

## Key features

- HTTP API and SMTP relay
- Message streams for transactional and broadcast email
- Inbound email processing
- Delivery, bounce and open webhooks
- Templates

## Authentication and integration

The HTTP API uses the `X-Postmark-Server-Token` header per server. SMTP uses the server token as username and password.

## Links

- [Official site](https://postmarkapp.com/)
- [API / webhook documentation](https://postmarkapp.com/developer)
