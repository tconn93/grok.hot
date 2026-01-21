# TODO.md - Lead Developer Task Breakdown (Express + Separate Dirs)

## Phase 0: Setup (1 week - Structure & Boilerplate)
- [x] Dirs created: `api/ web/ mobile/`
- [x] Backend files moved: `api/prisma/`, `api/openapi.yaml`
- [ ] **Backend (`api/`)**:
  - `cd api && npm init -y`
  - `npm i express cors helmet morgan compression @types/express @types/node typescript ts-node-dev dotenv zod`
  - `npm i -D @types/cors @types/morgan prisma @prisma/client`
  - `npx tsc --init` (strict mode)
  - `npx prisma generate` (from api/prisma/schema.prisma)
  - Create `api/src/app.ts`: Basic Express setup (no logic; middleware only).
  - Folders: `mkdir -p api/src/{domain,ports,adapters,infrastructure}`
  - `.env`: Copy root .env.example; `DATABASE_URL` etc.
- [ ] **Web (`web/`)**:
  - `cd web && npm create vite@latest . -- --template react-ts`
  - `npm i @tanstack/react-query axios zod lucide-react recharts`
  - PWA: `npm i vite-plugin-pwa`
- [ ] **Mobile (`mobile/`)**:
  - `cd mobile && npx create-expo-app . --template blank-typescript`
  - `expo install expo-router react-native-safe-area-context expo-linking`
- [ ] **Shared**:
  - Root `.github/workflows/ci.yml`: Lint/test all dirs.
  - `npm install -g prisma @openapitools/openapi-generator-cli` (types gen).
  - ADRs reviewed (001-007).
- [ ] Docker: `Dockerfile` per dir (dev/prod).
- [ ] Local stack: Docker Compose (PG + Redis).

## Phase 1: MVP Core (6 weeks)
### Week 1: Auth & Profiles (Express/Hexagonal)
- [ ] `api/src/adapters/auth.controller.ts`: OIDC middleware (passport-auth0).
  - `npm i passport passport-auth0 @types/passport`
- [ ] User/Profile CRUD: Domain service → Prisma repo → Express routes.
- [ ] OpenAPI impl: `swagger-jsdoc` or manual.
- [ ] Web: Auth pages + client list (Query).

### Week 2-3: Workouts
- [ ] Workout/Exercise models live (migrate).
- [ ] Builder UI (web); logger (mobile stub).
- [ ] Assign/log APIs + middleware (coachId filter).

### Week 4-5: Progress & OTEL
- [ ] Charts (Recharts); offline IndexedDB.
- [ ] `@opentelemetry/sdk-node` + Express instr.
- [ ] Local Jaeger/Zipkin.

### Week 6: Test/Deploy
- [ ] E2E (Cypress/Playwright).
- [ ] Railway deploy (api + PG).
- [ ] Seed data script.

## Guidelines (Strict)
- Hexagonal: Domain pure JS; no imports from adapters/infra.
- Commits: `feat(api): add workout port`.
- Tests: 80% Jest/Vitest per dir.
- No DB in controllers: `req.service.getWorkouts(req.user.coachId)`

**Next Action**: Complete Phase 0; tag PR \"phase-0\".