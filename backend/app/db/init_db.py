from sqlalchemy.orm import Session
from app.core.config import settings
from app.services.user_service import user_service
from app.schemas.user import UserCreate
from app.core.database import Base, engine
from app.models.user import User
from app.models.order import Order

# make sure all SQL Alchemy models are imported (app.db.base) before initializing DB
# otherwise, SQL Alchemy might fail to initialize relationships properly
# for more details: https://github.com/tiangolo/full-stack-fastapi-postgresql/issues/28

def init_db(db: Session) -> None:
    # Tables should be created with Alembic migrations
    # But if you don't want to use alembic, you can use this line:
    Base.metadata.create_all(bind=engine)

    user = user_service.get_by_email(db, email=settings.FIRST_SUPERUSER)
    if not user:
        user_in = UserCreate(
            email=settings.FIRST_SUPERUSER,
            password=settings.FIRST_SUPERUSER_PASSWORD,
            is_superuser=True,
            full_name="Initial Super User",
        )
        user = user_service.create(db, obj_in=user_in)
