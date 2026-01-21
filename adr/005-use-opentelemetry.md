# ADR 005: Observability - OpenTelemetry

## Status
Accepted

## Context
Mission-critical: Traces for &quot;why slow?&quot;; metrics for scale.

## Decision
OTEL SDK in NestJS/Prisma/React; Collector to Jaeger/Prometheus.

## Why
- Vendor-neutral standard.
- Auto-instr (HTTP, DB queries).
- vs Sentry: Costly; vs custom: Reinvent.

## Consequences
+10% overhead; docker-compose stack.
