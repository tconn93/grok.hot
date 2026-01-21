# ADR 001: Use Hexagonal (Ports &amp; Adapters) Architecture

## Status
Proposed → Accepted

## Context
MVP monolith must evolve to microservices without rewrite. Business logic (workouts, assignments) independent of NestJS/Prisma changes.

## Decision
Adopt Hexagonal: 
- **Core**: Domain entities/services (pure TS).
- **Ports**: Interfaces (e.g., `WorkoutRepositoryPort`).
- **Adapters**: Impl (PrismaWorkoutAdapter).
- Controllers call services via ports.

## Why
- Testability: Mock ports.
- Evolvability: Swap PG-&gt;Cassandra.
- Maintainability: No framework leakage.
- Alternatives: Vertical Slice (too flat for SaaS); DDD (overkill MVP).

## Consequences
- Boilerplate +5-10%.
- Enforce via ESLint.
