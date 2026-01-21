# ADR 002: Backend Framework - NestJS

## Status
Accepted

## Context
Need structured Node/TS backend &gt; Express (ad-hoc).

## Decision
NestJS v10+.

## Why
- Modules/Guards/Interceptors for auth/otel.
- CLI for scaffolding.
- Huge ecosystem (Prisma, Passport, OTEL).
- vs Express: No DI; vs Fastify: Less mature enterprise patterns.
- Stability: Used in Fortune 500.

## Consequences
Learning curve (1 day); pnpm add @nestjs/*.
