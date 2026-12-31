---
title: "Slack"
description: "Workplace messaging platform with incoming webhooks and a Web API."
url: "https://slack.com/"
docs_url: "https://api.slack.com/messaging/webhooks"
self_hosted: false
auth: "Webhook URL / Bot Token"
license: "Proprietary"
tags:
  - chat
  - webhook
  - bot
  - saas
---

# Slack

Slack is a hosted workplace messaging platform. Apps can post to channels through incoming webhooks or the `chat.postMessage` Web API method.

## Key features

- Incoming webhooks bound to one channel
- Web API with Block Kit formatted messages
- Interactive buttons and modals
- Events API and Socket Mode for bots

## Authentication and integration

Incoming webhooks are created per app and channel. The Web API uses OAuth bot tokens with scopes such as `chat:write`.

## Links

- [Official site](https://slack.com/)
- [API / webhook documentation](https://api.slack.com/messaging/webhooks)
