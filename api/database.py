# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
# from sqlalchemy import text

# DATABASE_URL = (
#     "postgresql://postgres:Rammy_7507@localhost:5432/storeintel"
# )

# engine = create_engine(DATABASE_URL)

# SessionLocal = sessionmaker(
#     autocommit=False,
#     autoflush=False,
#     bind=engine
# )

# with engine.connect() as conn:
#     result = conn.execute(text("SELECT current_database();"))
#     print("Connected Database:", result.scalar())


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = (
    "postgresql://postgres:Rammy_7507@localhost:5432/storeintel"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)