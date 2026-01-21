# ADR 006: Backend Framework - Express.js

## Status
Accepted

## Context
Previous decision (ADR 002) selected NestJS for structured enterprise patterns. User now directs use of Express.js for backend simplicity, MVP speed, and no monorepo complexity.

## Decision
Switch to Express.js v4+ with TypeScript and common middleware ecosystem.

## Why
- **User Directive**: Explicit preference overrides prior choices.
- **Mature & Stable**: 15+ years, battle-tested at scale (e.g., many Node apps).
- **Lightweight**: Minimal boilerplate; faster MVP iteration.
- **Compatible**: Works with Prisma, OTEL, Auth0 Passport, OpenAPI.
- **Hexagonal Alignment** (ADR 001): Manual enforcement via ports/adapters folders.

**Trade-offs vs NestJS**:
| Aspect | NestJS | Express |
|--------|--------|---------|
| Structure | Built-in (modules/DI) | Manual (folders/conventions) |
| Boilerplate | High | Low |
| Learning | Framework-specific | Vanilla Node/TS |
| Scale | Excellent | Good (with discipline) |

## Consequences
*Positive*:
- Simpler setup: `npm i express`.
- Easier debugging (less abstraction).

*Negative/Risks*:
- Spaghetti risk: **Mitigate** via strict hexagonal folders, no DB/middleware in routes.
- Manual guards/interceptors: Use middleware chain (helmet, cors, auth, otel).
- No CLI scaffolding: Document in TODO.md.
- **Enforcement**: Linting rules (eslint-plugin-boundaries); PR reviews.

## Implementation
```
api/
├── src/
│   ├── domain/     # Entities, services (pure)
│   ├── ports/      # Interfaces (outbound)
│   ├── adapters/   # Controllers, repos (Express/Prisma)
│   ├── infrastructure/ # Config, DB, OTEL
│   └── app.ts      # Compose (no logic)
├── prisma/
└── openapi.yaml
```
- Types: Generate from OpenAPI/Prisma.
- OTEL: `@opentelemetry/instrumentation-express`.

**Supersedes**: ADR 002 (NestJS).