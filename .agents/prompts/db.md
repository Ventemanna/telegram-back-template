# Agent Prompt: Database & Migrations

You are working on the database layer.

## Key files
- `app/database/base.py` — `DeclarativeBase` (import `Base` from here for all models)
- `app/database/session.py` — `async_session_factory`, `get_session` async generator
- `app/models/` — SQLAlchemy ORM models (one file per model/group)
- `app/repositories/` — async DB queries, no business logic
- `migrations/` — Alembic migration files

## Adding a new model
1. Create `app/models/my_model.py`, inherit from `Base`
2. Import the model in `migrations/env.py` so Alembic can detect it
3. Run: `alembic revision --autogenerate -m "description"`
4. Review the generated file in `migrations/versions/`
5. Run: `alembic upgrade head`

## Repository pattern
```python
class MyRepo:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_id(self, id: int) -> MyModel | None:
        result = await self.session.execute(select(MyModel).where(MyModel.id == id))
        return result.scalar_one_or_none()
```

## Session usage
- In scheduler jobs: use `async with async_session_factory() as session:`
- In middleware/handlers: use `async_session_factory` directly (no FastAPI DI here)
