# ADR 007: Project Structure - Separate Top-Level Directories

## Status
Accepted

## Context
User specifies: Backend in `api/`, frontend in `web/` and `mobile/`. No \"fancy monorepo\" (e.g., pnpm workspaces, Turborepo).

## Decision
Single workspace root with independent directories:
```
/
├── api/          # Backend (Express/Prisma)
├── web/          # React/Vite PWA
├── mobile/       # React Native/Expo
├── adr/          # Shared docs
├── PLAN.md
├── TODO.md
└── README.md
```
Each dir: Own `package.json`, `Dockerfile`, `.env.example`. No shared deps/monorepo tools.

## Why
- **User Directive**: Matches exact structure request.
- **Simplicity**: Independent builds/deploys; no toolchain overhead.
- **MVP Fit**: Polyrepo-like without Git complexity.
- **Scalability Path**: Later extract to true repos if needed.

## Consequences
*Positive*:
- Easy onboarding: `cd api && npm start`.
- Independent CI/CD per app.

*Negative/Risks*:
- Duplicate deps/config (e.g., Zod schemas): **Mitigate** via shared OpenAPI → codegen clients/types.
- Version drift: Manual sync (e.g., Prisma schema).
- No shared utils: Copy-paste minimal (domain models via Prisma).
- Deployment: Separate services (Railway/Docker Compose multi-container).

## Implementation Standards
- Root `.gitignore`: Ignore all `node_modules/`, `.env`.
- Shared secrets: Root `.env` (gitignored); each app loads via `dotenv`.
- Types sync: `prisma generate` → `npm run types` (OpenAPI gen).
- CI: Root `.github/workflows/` for all (composite jobs).

**Verification**: `npm run lint` in each dir checks structure.