# ADR 003: Database - PostgreSQL + Prisma

## Status
Accepted

## Context
Relational data (assignments, logs); ACID for consistency (assign+log).

## Decision
PG + Prisma ORM.

## Why
- ACID transactions for sagas.
- JSONB for flexible logs/schedules.
- RLS for tenancy.
- Prisma: Schema-first, TS types, migrations.
- vs Mongo: No ACID/joins; vs Supabase: Early lock-in.

## Consequences
PG costs low; scale via Citus later.
