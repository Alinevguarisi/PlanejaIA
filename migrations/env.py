# Alembic env - configurar para uso com async SQLAlchemy e app.models.db_models
# Para gerar migration: alembic revision --autogenerate -m "desc"
# Para aplicar: alembic upgrade head
from logging.config import fileConfig
from sqlalchemy import pool
from alembic import context
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.models.db_models import Base
from app.config import get_settings

config = context.config()
if config.config_file_name is not None:
    fileConfig(config.config_file_name)
target_metadata = Base.metadata
settings = get_settings()
config.set_main_option("sqlalchemy.url", settings.database_url.replace("+asyncpg", ""))


def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    from sqlalchemy import create_engine
    connectable = config.get_main_option("sqlalchemy.url")
    # Alembic usa engine síncrono (postgresql:// sem asyncpg)
    engine = create_engine(connectable, poolclass=pool.NullPool)
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
