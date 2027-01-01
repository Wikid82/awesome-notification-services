---
title: "Syslog / Remote Syslog"
description: "Standardized protocol for forwarding structured log and alert messages."
url: "https://datatracker.ietf.org/doc/html/rfc5424"
docs_url: "https://datatracker.ietf.org/doc/html/rfc5425"
hosting: protocol
auth: "None / TLS Client Cert"
license: "Open Standard (IETF)"
tags:
  - protocol
  - logging
  - alerting
  - tls
  - udp
  - tcp
  - open-standard
---

# Syslog / Remote Syslog

Syslog is an IETF-standardized protocol for sending event, log and alert messages from systems, network appliances and applications to a remote collector. Many monitoring tools and alerting daemons support Syslog forwarding as a lightweight, universally supported destination.

## Key features

- Standardized message format with facility, severity (0–7), timestamp, hostname, app name and structured data (RFC 5424)
- Backward compatibility with legacy BSD Syslog (RFC 3164)
- Transport mappings over UDP (port `514`, RFC 5426) and TLS-encrypted TCP (port `6514`, RFC 5425)
- Built-in support across Linux, BSD, network gear, firewalls and log collectors

## Authentication and integration

Plain UDP and TCP Syslog carry no built-in authentication or encryption and are normally restricted to isolated management networks. For authenticated and encrypted delivery over untrusted networks, RFC 5425 wraps Syslog in TLS over TCP port `6514` with server certificate verification and optional mutual TLS (mTLS) client certificates.

Senders write RFC 5424-formatted messages directly through the OS `syslog` API, standard language libraries, or forwarders such as `rsyslog` and `syslog-ng`.

## Links

- [RFC 5424 — The Syslog Protocol](https://datatracker.ietf.org/doc/html/rfc5424)
- [RFC 5425 — TLS Transport Mapping for Syslog](https://datatracker.ietf.org/doc/html/rfc5425)
- [RFC 5426 — Transmission of Syslog Messages over UDP](https://datatracker.ietf.org/doc/html/rfc5426)
- [RFC 3164 — The BSD Syslog Protocol](https://datatracker.ietf.org/doc/html/rfc3164)
