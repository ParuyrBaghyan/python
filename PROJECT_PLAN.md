# PhotoFeed API: Project Plan

A backend for a small photo-sharing app. Users sign up, upload photos, follow each other, like and comment on posts, and scroll a personal feed.

This is a portfolio project. The goal is a **production-style backend** that shows you can design, build, test and ship an API, not just write endpoints. The domain is simple on purpose, so the effort goes into architecture, data modelling, caching, testing and tooling.

---

## 1. Why this project

| It shows that you can… | Where |
|---|---|
| Design a REST API and relational schema | users, posts, follows, likes, comments |
| Do authentication properly | JWT access + refresh tokens, password hashing |
| Work with an async database stack | SQLAlchemy 2.0 async + PostgreSQL + Alembic |
| Use a cache for real reasons | feed caching, like counters, rate limiting |
| Handle files and third-party services | photo upload to ImageKit |
| Run work in the background | thumbnail/metadata jobs, notifications |
| Write tests that cover real behaviour | pytest + a real Postgres/Redis in Docker |
| Ship it | Docker Compose, CI on GitHub Actions, deploy |

---

## 2. Features

### MVP (must have)
- **Auth:** register, log in, refresh token, log out, get current user.
- **Users:** public profile, edit own profile, avatar upload.
- **Posts:** create a post with a photo and caption, view, edit caption, delete own post.
- **Follows:** follow and unfollow users, list followers and following.
- **Likes:** like and unlike a post, see the like count.
- **Comments:** add, list (paginated), delete own comment.
- **Feed:** posts from people you follow, newest first, cursor-paginated.

### Nice to have (after the MVP)
- Hashtags and search by hashtag.
- Notifications ("X liked your post"), stored in Postgres and delivered through a background worker.
- "Explore" page with trending posts, computed from a Redis sorted set.
- Soft delete and an admin role that can remove posts.
- WebSocket endpoint for live notifications.

---

## 3. Tech stack

| Area | Tool | Why |
|---|---|---|
| Web framework | **FastAPI** | async, automatic OpenAPI docs, Pydantic validation |
| Validation / settings | **Pydantic v2**, **pydantic-settings** | typed request/response schemas; config loaded from env vars |
| Database | **PostgreSQL 16** | relational data with constraints (unique follows, unique likes) |
| ORM | **SQLAlchemy 2.0 (async)** + **asyncpg** | modern typed ORM, non-blocking DB access |
| Migrations | **Alembic** | versioned schema changes; never `create_all()` in production |
| Cache / counters / rate limits | **Redis 7** | fast reads for feeds and counters; atomic increments |
| Background jobs | **ARQ** (Redis-based) | lightweight async task queue that reuses Redis. Celery is the heavier alternative |
| File storage | **ImageKit** | photo hosting, CDN, on-the-fly resizing |
| Auth | **PyJWT**, **pwdlib[argon2]** | signed tokens; modern password hashing |
| Testing | **pytest**, **pytest-asyncio**, **httpx**, **factory-boy** | async API tests against real services |
| Code quality | **Ruff** (lint + format), **mypy**, **pre-commit** | consistent style; type errors caught before CI |
| Packaging | **uv** + `pyproject.toml` | fast, reproducible dependency management with a lock file |
| Containers | **Docker**, **Docker Compose** | one command starts the API, Postgres, Redis and the worker |
| CI | **GitHub Actions** | lint, type-check, test and build on every push |
| Logging | **structlog** (JSON logs) | structured logs with a request ID for tracing |

---

## 4. Architecture

```
            ┌────────────┐
 client ──▶ │  FastAPI   │──── SQLAlchemy ───▶ PostgreSQL
            │  (uvicorn) │──── redis-py ─────▶ Redis ◀──── ARQ worker
            └─────┬──────┘                        │             │
                  └───────── upload ─────▶ ImageKit ◀──────────┘
```

### Layers inside the app
Each layer only talks to the one below it:

1. **Routers** (`api/`): HTTP only. Parse the request, call a service, return a schema. No SQL here.
2. **Services** (`services/`): business rules, e.g. "you can't follow yourself" or "only the author can delete a post".
3. **Repositories** (`repositories/`): all database queries for one model.
4. **Models** (`models/`): SQLAlchemy tables. **Schemas** (`schemas/`): Pydantic request/response shapes.

Dependencies (DB session, current user, Redis client) are passed in with FastAPI's `Depends`, which makes them easy to replace in tests.

---

## 5. Data model

```
users
  id (PK, UUID) · username (unique) · email (unique) · password_hash
  bio · avatar_url · created_at

posts
  id (PK) · author_id (FK users) · image_url · image_file_id · caption
  created_at · updated_at
  INDEX (author_id, created_at DESC)

follows
  follower_id (FK users) · followee_id (FK users) · created_at
  PRIMARY KEY (follower_id, followee_id)
  CHECK (follower_id <> followee_id)

likes
  user_id (FK users) · post_id (FK posts, ON DELETE CASCADE) · created_at
  PRIMARY KEY (user_id, post_id)

comments
  id (PK) · post_id (FK posts, ON DELETE CASCADE) · author_id (FK users)
  body · created_at
  INDEX (post_id, created_at)
```

Design choices worth explaining in an interview:
- **Composite primary keys** on `follows` and `likes` make duplicates impossible at the database level, not just in Python.
- **`ON DELETE CASCADE`** removes a post's likes and comments with it.
- **Index on `(author_id, created_at DESC)`** keeps the feed query fast.
- **Store `image_file_id`** from ImageKit, so the image can be deleted there when the post is deleted.

---

## 6. API endpoints

All routes live under `/api/v1`. Interactive docs are at `/docs`.

| Method | Path | Auth | Description |
|---|---|---|---|
| POST | `/auth/register` | – | create an account |
| POST | `/auth/login` | – | returns access + refresh tokens |
| POST | `/auth/refresh` | refresh | new access token |
| POST | `/auth/logout` | ✓ | revokes the refresh token |
| GET | `/users/me` | ✓ | current user |
| PATCH | `/users/me` | ✓ | update bio, avatar |
| GET | `/users/{username}` | – | public profile + counts |
| POST | `/users/{username}/follow` | ✓ | follow |
| DELETE | `/users/{username}/follow` | ✓ | unfollow |
| GET | `/users/{username}/followers` | – | paginated |
| GET | `/users/{username}/following` | – | paginated |
| POST | `/posts` | ✓ | multipart upload: image + caption |
| GET | `/posts/{id}` | – | single post |
| PATCH | `/posts/{id}` | author | edit caption |
| DELETE | `/posts/{id}` | author | delete post + image |
| POST | `/posts/{id}/like` | ✓ | like (idempotent) |
| DELETE | `/posts/{id}/like` | ✓ | unlike |
| GET | `/posts/{id}/comments` | – | cursor-paginated |
| POST | `/posts/{id}/comments` | ✓ | add comment |
| DELETE | `/comments/{id}` | author | delete comment |
| GET | `/feed` | ✓ | posts from followed users |
| GET | `/health` | – | liveness: app is up |
| GET | `/health/ready` | – | readiness: DB and Redis reachable |

Conventions:
- **Errors** always have the same shape: `{"error": {"code": "post_not_found", "message": "..."}}`.
- **Pagination** uses a cursor (`?cursor=...&limit=20`), not `offset`, so the feed stays correct while new posts arrive.
- **Status codes:** `201` on create, `204` on delete, `409` on duplicates, `403` when it isn't your resource.

---

## 7. How Redis is used

Each use has a clear reason, which is what an interviewer will ask about.

| Use | Redis structure | Detail |
|---|---|---|
| **Feed cache** | string (JSON) per user, TTL 60s | `feed:{user_id}:first_page`. Deleted when someone you follow posts |
| **Like counts** | `INCR` / `DECR` on `post:{id}:likes` | fast counters. Postgres stays the source of truth and the counter is rebuilt from it if missing |
| **Rate limiting** | `INCR` + `EXPIRE` per IP/user per minute | e.g. 5 login attempts/min, 30 uploads/hour. Returns `429` |
| **Refresh token denylist** | key with TTL = token lifetime | logout makes the token unusable |
| **Trending posts** (later) | sorted set `trending`, score = recent likes | powers the Explore page |
| **Job queue** | ARQ uses Redis lists | background tasks |

The rule to follow and explain: **Postgres is the source of truth; Redis is only for speed.** If Redis is wiped, the app still works, just slower.

---

## 8. Background jobs (ARQ worker)

- After an upload: read image metadata (size, dimensions) and store it.
- When a post is deleted: delete the file from ImageKit, with retries.
- Notifications: write "X liked your post" rows without slowing down the like request.

The API only **enqueues** the job and returns immediately. The worker runs in its own container.

---

## 9. Project structure

```
fastapi-project/
├── app/
│   ├── main.py              # create_app(): routers, middleware, lifespan
│   ├── core/
│   │   ├── config.py        # Settings (pydantic-settings, reads .env)
│   │   ├── security.py      # hashing, JWT create/verify
│   │   ├── logging.py       # structlog setup
│   │   └── errors.py        # custom exceptions + handlers
│   ├── db/
│   │   ├── session.py       # async engine + session dependency
│   │   └── base.py          # declarative Base
│   ├── models/              # user.py, post.py, follow.py, like.py, comment.py
│   ├── schemas/             # Pydantic in/out models per resource
│   ├── repositories/        # DB queries per model
│   ├── services/            # business logic, ImageKit client, cache helpers
│   ├── api/
│   │   ├── deps.py          # get_db, get_current_user, get_redis
│   │   └── v1/              # auth.py, users.py, posts.py, feed.py, health.py
│   └── worker/
│       └── tasks.py         # ARQ tasks + WorkerSettings
├── migrations/              # Alembic
├── tests/
│   ├── conftest.py          # test DB, client, user factories
│   ├── unit/
│   └── integration/
├── docker/
│   └── Dockerfile
├── docker-compose.yml       # api, worker, postgres, redis
├── .env.example             # every variable, no real values
├── .gitignore               # includes .env
├── .pre-commit-config.yaml
├── pyproject.toml           # deps + ruff + mypy + pytest config
├── uv.lock
├── Makefile                 # make up / test / lint / migrate
└── README.md                # what it is, how to run it, screenshots of /docs
```

---

## 10. Good practices checklist

**Configuration and secrets**
- [ ] All settings come from environment variables through a `Settings` class. Nothing is hard-coded.
- [ ] `.env` is in `.gitignore`. `.env.example` is committed with placeholder values.
- [ ] Different settings for `dev`, `test` and `prod`.

**Code quality**
- [ ] Ruff for lint and format, mypy in strict mode for `app/`.
- [ ] pre-commit runs Ruff and mypy before every commit.
- [ ] Type hints everywhere. Separate Pydantic schemas for input (`PostCreate`) and output (`PostRead`); never return ORM models directly.

**Database**
- [ ] Every schema change is an Alembic migration.
- [ ] Constraints in the database (unique, foreign keys, checks), not only in Python.
- [ ] No N+1 queries. Use `selectinload` / joins for the feed, and check with SQL logging.

**Security**
- [ ] Argon2 password hashing. Short-lived access tokens (15 min), longer refresh tokens (7 days).
- [ ] Rate limits on login and upload.
- [ ] Upload validation: allowed content types, max file size.
- [ ] CORS configured explicitly. No `*` in production.

**Testing**
- [ ] Integration tests run against real Postgres and Redis (Docker), not mocks.
- [ ] Each test runs in a transaction that is rolled back, so tests stay isolated.
- [ ] ImageKit is mocked in tests. Never call the real service from CI.
- [ ] Aim for about 80% coverage, with tests for permission rules (e.g. "user B can't delete user A's post").

**Operations**
- [ ] `/health` and `/health/ready` endpoints.
- [ ] JSON logs with a request ID on every line.
- [ ] Multi-stage Dockerfile running as a non-root user.
- [ ] GitHub Actions: lint → type-check → tests (with Postgres/Redis service containers) → build image.

---

## 11. Roadmap

Each phase ends with something that works and is committed.

| Phase | Goal | Done when |
|---|---|---|
| **0. Setup** | tooling | `pyproject.toml` with uv, Ruff, mypy, pre-commit, `.gitignore`, `.env.example`; `Settings` class; app runs |
| **1. Infrastructure** | services up | `docker compose up` starts API + Postgres + Redis; `/health/ready` checks both |
| **2. Database** | first tables | async session, `users` model, first Alembic migration |
| **3. Auth** | log in | register, login, refresh, `/users/me`; tests for all of them |
| **4. Posts** | upload | create post with ImageKit upload, get, edit, delete; permission tests |
| **5. Social** | interactions | follows, likes, comments with DB constraints and tests |
| **6. Feed** | main feature | cursor-paginated feed, then Redis caching and invalidation |
| **7. Redis extras** | speed and safety | like counters, rate limiting, token denylist |
| **8. Worker** | background work | ARQ worker container; image cleanup and notifications |
| **9. CI** | automation | GitHub Actions pipeline green on every push |
| **10. Deploy + README** | show it | deployed to Render, Railway or Fly.io; README with architecture diagram, run instructions and a link to live `/docs` |

---

## 12. What to put in the README at the end

Recruiters spend about a minute on it:
1. One sentence on what the project is, plus a link to the live `/docs`.
2. An architecture diagram, like the one in section 4.
3. A tech stack list.
4. "Run locally in one command": `cp .env.example .env && docker compose up`.
5. **Design decisions**: three or four short paragraphs, e.g. why cursor pagination, why Postgres is the source of truth and Redis is only a cache, how you prevent duplicate likes.
6. How to run the tests, plus a CI badge.
