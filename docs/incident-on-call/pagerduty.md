---
title: "PagerDuty"
description: "Incident response platform with on-call scheduling and escalations."
url: "https://www.pagerduty.com/"
docs_url: "https://developer.pagerduty.com/docs/events-api-v2-overview"
self_hosted: false
auth: "Integration Key / API Token"
license: "Proprietary"
tags:
  - incident
  - on-call
  - escalation
  - saas
---

# PagerDuty

PagerDuty is a hosted incident management platform that turns events from monitoring tools into incidents routed to on-call responders.

## Key features

- Events API v2 for triggering and resolving incidents
- On-call schedules and escalation policies
- Push, SMS and phone call notifications
- Many prebuilt monitoring integrations
- REST API for account management

## Authentication and integration

Events are sent with a routing (integration) key tied to a service. The REST API uses an API token in the `Authorization` header.

## Links

- [Official site](https://www.pagerduty.com/)
- [API / webhook documentation](https://developer.pagerduty.com/docs/events-api-v2-overview)
