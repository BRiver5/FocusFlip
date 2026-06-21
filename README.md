# FocusFlip — Memory Match Game

> Keep your eyes sharp and your memory sharper.

A complete, offline-first memory-match (pairs) game. Flip cards, find matching
pairs, beat your best time and move count. Three difficulties, three themes,
smooth UI-thread animations, and real progress charts backed by your own
anonymous play history.

No accounts, no login, no ads, no trackers.

## Repository layout

```
/frontend   Expo SDK 54 / React Native / TypeScript app (the game)
/backend    FastAPI + SQLAlchemy service (anonymous stats sync)
/docs       Privacy policy + store-listing notes
```

## Quick start

### Backend (optional — game works without it)

```bash
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1        # Windows; use source .venv/bin/activate elsewhere
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npx expo start
```

See [frontend/README.md](frontend/README.md) for the full local `.aab` build
pipeline (Android Studio + JDK 17, no EAS cloud) and
[backend/README.md](backend/README.md) for API details.

## How it works

- **Gameplay** is 100% client-side: deck building, shuffling, flip/match/mismatch
  logic, timer, and move counting all run on-device and work in airplane mode.
- **Personal bests** (best time + best moves per difficulty and theme) are cached
  locally in AsyncStorage for instant, offline "New best!" checks.
- **Stats sync** is best-effort: completed games POST to the backend in the
  background; if offline, they queue and retry on next launch. The Stats screen
  shows real charts from real history, with a friendly empty state and an
  "offline data" fallback — never fabricated numbers.

## Features

- 3 difficulties: Easy 4x4, Medium 5x4, Hard 6x4 (generic grid that scales to
  the screen).
- 3 themes: Garden Harvest, Safari Friends, Dream Pets — each with its own emoji
  set and color palette.
- Reanimated flip / match-pop / mismatch-shake / confetti animations on the UI
  thread.
- Settings: sound and haptics toggles.

## Privacy

The only data ever transmitted is an anonymous device UUID plus gameplay stats
(theme, grid size, time, moves). See [docs/privacy-policy.md](docs/privacy-policy.md).
