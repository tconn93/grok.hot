# FitCoach Pro - Architectural Plan (Updated for Express & Separate Dirs)

## Executive Summary
FitCoach Pro remains a **multi-tenant SaaS platform** using **Hexagonal (Ports & Adapters) Monolith** in `api/`. Rapid MVP via user-preferred Express.js. Core logic isolated; future microservices possible.

**Updated Structure** (ADR 007):
```
├── api/     # Backend monolith
├── web/     # React PWA
├── mobile/  # React Native
└── docs/    # ADRs, PLAN
```
**Key Guardrails** (unchanged):
- Hexagonal: No infra in domain.
- Multi-tenancy: `coachId` filtering.
- Observability: OTEL everywhere.
- Security: OIDC/JWT.

## Non-Functional Analysis (Unchanged)
| Concern | Requirement | Mitigation |
|---------|-------------|------------|
| **Scalability** | 1k coaches/100k clients | PG partitioning; replicas; horizontal scale. |
| **Availability** | 99.9% | Multi-AZ; circuit breakers. |
| **Security** | OAuth2/OIDC; RBAC | Auth0; RLS. |
| **Risks** | Tech debt in Express | Folder enforcement; ADRs. **New SPOF**: Manual structure. |

## Tech Stack & ADRs
- **Backend** (`api/`): Express.js + TS (ADR 006). Prisma PG (003), Auth0 OIDC (004), OTEL (005).
- **Frontend** (`web/`): React 18 + Vite + TanStack Query + Zod. PWA.
- **Mobile** (`mobile/`): React Native (Expo).
- **Real-time**: Socket.io (Express) or Supabase later.
- **Deployment**: Docker per dir; Railway/Render multi-service.

**Data Models & API**: Unchanged (`api/prisma/schema.prisma`, `api/openapi.yaml`).

## Technical Blueprint (Unchanged)
Data models, API specs as before. Hexagonal in `api/src/`:
```
domain/    # WorkoutService (pure funcs)
ports/     # IWorkoutRepo
adapters/  # ExpressWorkoutController, PrismaWorkoutRepo
```

## Implementation Roadmap
See updated TODO.md. **Lead Dev**: Follow phases; PRs must link ADRs.

## Changes from Prior
- Backend: NestJS → Express (user pref, less overhead).
- Structure: Monorepo → Separate dirs (simpler ops).
- **Stability Focus**: Express folders mimic Nest modules.