# ADR 004: Authentication - OIDC with Auth0

## Status
Accepted

## Context
Secure, scalable auth. Email/pw + social. RBAC.

## Decision
Auth0 for OIDC discovery; NestJS Passport strategy.

## Why
- Managed: No self-host vuln.
- Scopes/roles in JWT.
- MFA, anomalies detection.
- Free tier sufficient MVP.
- vs Firebase: Google lock; vs Keycloak: Ops burden.

## Consequences
$23/mo prod; extract coachId from claims.
