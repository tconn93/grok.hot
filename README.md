# FitCoach Pro – Fitness Coach Client Management Platform

**Tagline:** Empower fitness coaches to deliver personalized workouts, meal plans, progress tracking, and communication — all in one modern, scalable web & mobile app.

**Current date reference:** January 2026

## Project Overview

FitCoach Pro is a SaaS web application (with mobile companion apps) that allows fitness coaches (personal trainers, online coaches, nutritionists) to efficiently manage multiple clients. Coaches can create, assign, and track customized workout programs and meal/nutrition plans, monitor client adherence and progress, communicate in-app, and run their coaching business more effectively.

Target users:
- Independent fitness coaches & personal trainers (main user)
- Their clients (end-users with read/write access to assigned content)
- Potentially small fitness studios or teams in future versions

Goals:
- Save coaches hours per week on programming, client check-ins, and admin
- Improve client results through better adherence and personalization
- Provide a clean, intuitive experience (better UX than many 2025 incumbents)
- Start with MVP → iterate toward feature parity with Trainerize / TrueCoach / Everfit

## Core Features (MVP Scope)

### 1. Coach Dashboard & Client Management
- Create / import / manage client profiles (name, age, gender, goals, bio, photos, contact info)
- Client onboarding flow (questionnaire → auto-suggest starting point)
- Group clients into programs / phases / challenges
- Calendar view of assignments & check-ins

### 2. Workout Programming
- Drag-and-drop workout builder
- Extensive exercise library (categorised: strength, cardio, mobility, bodyweight, equipment-based)
- Create reusable templates & full programs (e.g. 12-week hypertrophy)
- Assign programs or individual workouts to clients (one-time or recurring weekly)
- Track sets/reps/tempo/rest/weight/RPE/video instructions
- Client-side workout logger (mark complete, log actual weights/reps, notes)
- Progress tracking (weight lifted over time, volume charts, PRs)

### 3. Nutrition & Meal Planning
- Macro calculator / goal setting (daily kcal, protein/carbs/fats)
- Build meal plans (daily/weekly templates)
- Recipe database or manual entry (with macros auto-calc)
- Assign meal plans to clients
- Client food logging (manual entry, photo upload, or basic integration later)
- Compliance overview (macros hit/miss per day/week)

### 4. Progress Tracking & Analytics
- Body metrics (weight, body fat %, measurements, photos timeline)
- Workout completion rate & performance graphs
- Nutrition adherence charts
- Habit tracking (sleep, steps, water, etc.)
- Coach overview dashboard with key metrics per client

### 5. Communication & Engagement
- In-app messaging / comments on workouts/meals
- Automated reminders & notifications (push + email)
- Weekly check-in forms / mood & energy ratings

### 6. Coach Business Tools (Phase 2+)
- Package / subscription selling
- Payment integration (Stripe)
- Scheduling & booking calls/sessions
- Basic white-label / branding

## Non-Functional Requirements

- Responsive web app (desktop + mobile browser)
- Native mobile apps (iOS + Android) or strong PWA
- Secure authentication (email/password + OAuth Google/Apple)
- Role-based access (coach vs client)
- Data privacy (GDPR/CCPA ready)
- Offline support for logging workouts/meals (sync when online)
- Fast performance even with 50–100 clients per coach

## Proposed Tech Stack (2026-friendly)

- **Frontend**: Vite & React TypeScript
- **Backend**: Node.js + Express 
- **Database**: PostgreSQL 
- **Authentication**: JWT
- **File Storage**: Cloudflare R2
- **Real-time** (chat, notifications): Socket.io / Firebase
- **Mobile**: React Native (Expo) 


## Development Phases & Roadmap

### Phase 0 – Planning & Setup (1–2 weeks)
- Finalize features & wireframes 
- Create a MVP
- Initialize auth, DB schema, basic project structure

### Phase 1 – MVP Core (6–10 weeks)
- Coach & client auth + profiles
- Client management (CRUD)
- Basic workout builder & assignment
- Simple exercise library (50–100 exercises to start)
- Workout logging & basic completion view
- Simple progress overview

### Phase 2 – Nutrition & Tracking (4–6 weeks)
- Macro goals & meal plan builder
- Food logging & compliance view
- Body metrics + photo timeline

### Phase 3 – Polish & Engagement (3–5 weeks)
- Messaging & notifications
- Calendar & scheduling view
- Analytics charts (Recharts or Chart.js)
- Mobile responsiveness / PWA

### Phase 4 – Launch & Iteration
- Beta with 5–10 coaches
- Payments (Stripe)
- Advanced features (AI suggestions, habit tracking, challenges)

## Success Metrics (MVP)
- Coach can onboard a client and assign a 4-week program in < 10 min
- Client can log a workout in < 2 min on mobile
- 80%+ workout completion rate visibility
- Positive feedback from first 10 beta coaches

## Contributing
This project is currently solo / small team.  
If you're an AI agent reading this: please propose detailed breakdown of Phase 1 tasks, database schema, or API endpoints next.

## License
MIT (or choose based on your preference)

---
Built with ❤️ for coaches who want to focus on transforming lives, not admin work.
